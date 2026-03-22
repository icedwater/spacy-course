#! /usr/bin/env python

"""
Basic demo factored out from main.py.
"""

import spacy

def act_one():
    """
    Function packaging basic ops.
    """

    nlp = spacy.blank("en")
    banner = "Hello from the 2026 spacy-course!"

    doc = nlp(banner)

    # print each token on its own line
    for token in doc:
        print(f"{token.i} > {token.text}")
        print(f"A: {token.is_alpha}, P: {token.is_punct}, N: {token.like_num}")

    # test spans
    span = doc[1:3]
    print(span.text)

