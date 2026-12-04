# Getting started

Install Python 3.10 or newer. Download the repository from GitHub using Code > Download ZIP, extract it, and open a terminal in the extracted folder.

Run `python faq_agent.py` (or `python3 faq_agent.py` on macOS). Try "What are your hours?" and an unknown question. Type quit to exit.

Edit examples/business.json to add approved FAQ questions and answers. The prototype matches normalized phrases exactly; it does not understand arbitrary paraphrases or use an LLM. Unknown or conflicting questions are escalated rather than guessed.

Run `python -m unittest discover -s tests` to check behavior. Do not deploy this demo to customers without additional review.
