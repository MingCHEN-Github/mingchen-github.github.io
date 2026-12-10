"""Present Ming Chen's fixed-budget language-model training study."""

from html import escape
from pathlib import Path


MAINRUN_CARD = {
    "title": "Mainrun GPT-style model optimisation",
    "area": "ai",
    "meta": "Transformer optimisation · 2026",
    "summary": "I tested optimiser, batch-size and embedding changes across 197 seven-epoch runs on Hacker News titles. The selected recipe lowered character-normalised validation loss from 1.7519 to 1.1128 on the development split.",
    "url": "/engineering/reproducible-training/",
    "image": "/assets/figures/mainrun-validation.png",
    "width": 1280,
    "height": 760,
    "alt": "Validation scores fall during training. At 8.2 million targets, the baseline reaches 1.7519 and the selected model reaches 1.1128.",
}


def report_links():
    papers = Path(__file__).resolve().parents[1] / "src" / "static" / "papers"
    links = []
    for name, label in (("mainrun-short.pdf", "Technical report (18 pages)"),
                        ("mainrun-long.pdf", "Technical reference (71 pages)")):
        if (papers / name).is_file():
            links.append(f'<a href="/assets/papers/{name}">{label}</a>')
    if not links:
        links.append('<a href="/publications/#reports">Technical reports</a>')
    return '<nav class="rs-links" aria-label="Mainrun technical reports">' + "".join(links) + "</nav>"


def mainrun_page(layout):
    title = MAINRUN_CARD["title"]
    description = ("Ming Chen’s Mainrun assessment study comparing GPT-style language models "
                   "under a seven-epoch training budget, with controlled comparisons and CPU and CUDA verification.")
    chart = MAINRUN_CARD["image"]
    return layout(title, description, f"""
    <main id="main" class="research-page">
      <header class="rs-hero"><div class="container">
        <nav class="rs-breadcrumb" aria-label="Breadcrumb"><a href="/#work">Work</a><span aria-hidden="true">/</span>ML engineering</nav>
        <p class="rs-meta">Mainrun technical assessment · September 2026</p>
        <h1>Optimising a GPT-style model in seven epochs</h1>
        <p class="rs-intro">I trained decoder-only Transformers to predict the next token in Hacker News titles. Across 197 runs, I varied the optimiser, architecture and batch size while keeping data exposure fixed. The selected recipe reduced the development validation score by 36.48% relative to the local baseline.</p>
        {report_links()}</div></header>
      <div class="container rs-case-grid">
        <aside class="rs-facts" aria-label="Experiment details"><dl>
          <dt>Role</dt><dd>ML engineering assessment</dd>
          <dt>Data</dt><dd>90,000 training titles<br>10,000 validation titles</dd>
          <dt>Search</dt><dd>9 campaigns · 197 completed runs, including controls and repeats</dd>
          <dt>Tools</dt><dd>PyTorch · Python · CUDA</dd>
        </dl></aside>
        <article class="rs-article">
          <section id="question"><h2>Compare models at the same data exposure</h2>
            <p>I first reproduced the starting model locally. I fixed the dataset, token order, tokenizer, random seed and evaluation procedure, then trained each model from fresh weights. The score adds up the losses for the scored validation tokens and divides by the character count of the full validation text. A lower score means the model assigned more probability to the observed tokens.</p>
            <figure class="rs-figure"><a href="{chart}" aria-label="Open full-size validation score chart">
              <img src="{chart}" width="1280" height="760" loading="lazy" alt="{escape(MAINRUN_CARD['alt'])}"></a>
              <figcaption>Each curve connects 23 validation measurements from one run. Both models processed 8,200,192 training targets. Smaller batches gave the selected model 4,004 updates against 1,001 for the baseline, so the 36.48% score reduction compares equal data exposure with different computational costs.</figcaption>
            </figure>
          </section>
          <section id="implementation"><h2>Find which changes survive a controlled comparison</h2>
            <p>I began with the optimiser, learning-rate schedule and batch size, then tested how model shape and attention affected the result. Some changes depended on the rest of the recipe. For example, a gated feed-forward layer called SwiGLU raised the validation score in one configuration but lowered it after I redistributed model capacity into eight blocks.</p>
            <p>The most focused test concerned the weight matrix shared by the input token lookup and the output predictions. The two uses contribute separate gradients during training. Holding the rest of the model fixed, I halved the input lookup’s contribution. The final score fell from 1.114502 to 1.112843, an improvement of 0.001659 on this split. This isolates one change within the selected family of models.</p>
          </section>
          <section id="verification"><h2>Make the selected run repeatable</h2>
            <p>I separated model definition, optimiser updates, input preparation and run logging into modules. Saved configurations, input hashes and per-run logs let me trace a score back to the settings that produced it.</p>
            <p>After the nine campaigns, I trained the selected model again from scratch on CUDA and CPU. CUDA reproduced the checked training trajectory and final model, optimiser and scheduler states exactly. CPU completed the same protocol with a score of 1.114065. These two verification runs are separate from the 197 campaign runs.</p>
          </section>
          <section id="scope"><h2>What the score establishes</h2>
            <p>The experiment identifies a better recipe for this assessment’s fixed development split. Model selection repeatedly used the same validation titles and seed, and the inherited tokenizer had been fitted on titles from both splits. Performance on unseen titles and variation across seeds remain unmeasured.</p>
          </section>
        </article>
      </div>
    </main>""", "work", contact=False)
