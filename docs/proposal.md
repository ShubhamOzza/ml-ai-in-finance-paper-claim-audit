# Proposal: checking my AI-in-finance paper against its sources

## The question

How much of the Paper Project I submitted for Fundamentals of Machine Learning (Fall 2025) is supported by the sources it relied on?

## Why

The paper has footnote numbers but no reference list, so nothing in it can be checked as it stands. The course had no dataset for this project, so a notebook would add nothing; what the paper needs before it goes on my portfolio is a source for every checkable claim.

## Plan

1. List every claim that names a number, a company's practice, a study or a framework. Leave out general statements with nothing to check.
2. For each, find the primary source if I can, or the closest named one, and write down what it actually says.
3. Give each claim one verdict from a fixed list (verified, partly, misattributed, wrong, not found) and keep the evidence next to it in a CSV.
4. Compute the counts from the CSV, render the README from them, and test that the two stay in sync.

## Limits

The audit was done after submission, and the claims were listed with the paper in front of me, so nothing here is blind. "Not found" means I could not find a source, not that none exists.
