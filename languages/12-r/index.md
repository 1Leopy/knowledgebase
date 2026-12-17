# R

## What R is

**R is a programming language made for statistics: you load data, summarise and plot it, and draw samples from any distribution in a few lines.**

**Conversion status:** **the whole subject written to the teaching standard Dec 2026, beast phase complete** (lessons 01–07, 29,386 words by `wc -w` over the lesson files 01–07; What-first openings, numbered terms, asserted pictures, tagged quizzes, practice with a Done-when; no R exists on the recording machine, so programmes are labelled written-not-run and every numeric claim is computed in pure-Python models with fixed seeds — sampling traces labelled modelled-not-R, since R's `set.seed` stream differs — the MATLAB modelled discipline). The beast phase adds the logwatch capstone (lessons 05–07) and the [[languages/12-r/interview/index|R interview bank]] in `interview/` (three files, 32 questions).

## Where to start

1. [[languages/12-r/01-introduction-to-r|01 — Introduction to R]]: installing R, the console, vectors, data frames and scripts.
2. [[languages/12-r/01a-control-structures-functions-and-the-apply-family|01a — Control Structures, Functions and the Apply Family]]: if, loops, writing functions, and apply, lapply and sapply. *Coming soon.*
2. [[languages/12-r/02-sampling-from-distributions|02 — Sampling from Distributions]]: drawing samples from Bernoulli, geometric, Poisson, Gaussian and gamma distributions.
3. [[languages/12-r/03-probability-ideas-in-r|03 — Probability Ideas in R]]: seeing conditioning, convolutions and the law of large numbers by simulation.
4. [[languages/12-r/04-modelling-real-data|04 — Modelling Real Data]]: fitting a model to real data and checking the fit with plots.
5. [[languages/12-r/05-capstone-1-parsing-and-aggregating-logwatch|05 — Capstone 1: Parsing and Aggregating Logwatch]]: parsing a 24-line log fixture into vectors and a frame, and aggregating by host, path and status class.
6. [[languages/12-r/06-capstone-2-simulating-the-success-rate|06 — Capstone 2: Simulating the Success Rate]]: one seeded simulation of the fixture success rate, read checkpoint by checkpoint.
7. [[languages/12-r/07-capstone-3-fitting-and-reporting-logwatch|07 — Capstone 3: Fitting and Reporting Logwatch]]: one exact least-squares fit on generated daily counts, residuals checked, extrapolation flagged, and the full programme reported.

Interview prep: [[languages/12-r/interview/index|R Interview Prep]] — 32 questions on vectors and data frames, sampling and probability, and modelling honesty.

## About this course

- **Status:** planned on 2026-12-05 from the GEG 222 (Introduction to Engineering Statistics (laboratory)) outline in the [[old-unilag-systems-engineering/index|Old UNILAG Systems Engineering]] course guide. Lessons 01–04 written Dec 2026; beast phase (logwatch capstone lessons 05–07 and interview bank) completed Dec 2026, still modelled-not-run — extraction here means lesson fences' modelled traces re-verified by re-running the script models, with a LIVE-style queue for the first real R run.
