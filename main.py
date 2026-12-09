#!/usr/bin/env python3
"""The 72-Hour Zero-Capital $500 Playbook.

Writes one tight, step-by-step playbook to /output/entry.txt:
a solo developer with $0 upfront capital uses an AI coding
assistant to earn a first $500 in 72 hours, paid on completion.
Every step names the exact platform, the exact buyer and pain,
the exact deliverable, the exact price, and the exact outreach
script. Stdlib only.
"""

import os

PLAYBOOK = """$500 IN 72H: FIX BROKEN MOBILE CHECKOUTS
H0: Upwork, search "Shopify mobile checkout broken", filter Payment verified, $100-$500, posted <24h. Pick 5 shops whose 1-star reviews say "can't check out on my phone".
H1: Send each owner: "Hi [Name], I checked your store on iPhone 14 - your checkout button overlaps the cart on Safari; 3 of your last 5 reviews say buyers gave up. I fix it in 24h for $100, you pay only after testing it on your phone. Shall I start?"
H2-26: Paste the theme code into Claude: "Fix the mobile checkout overlap on Safari iPhone, keep the theme, show before/after screenshots." Test on your phone; film the fixed checkout in a 30s video.
H27: Send the fixed theme + video, invoice $100 via PayPal. Owner tests it, pays, leaves a 5-star review.
H28-72: Repeat for the other 4 shops. 5 x $100 = $500. First $100 lands H27, last by H72. Twist: paste job 1's 5-star review into every later pitch - your proof does the selling.
Cost: $0. Free Upwork account, free Claude tier."""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(PLAYBOOK)
    print("wrote %s (%d characters)" % (path, len(PLAYBOOK)))


if __name__ == "__main__":
    main()
