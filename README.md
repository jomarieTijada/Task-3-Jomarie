# Project 3: AI Recommendation Logic 🎯

## Description
This repository contains a **Character Synergy Recommender** developed for the DecodeLabs Industrial Training. Moving beyond basic rule-based systems and supervised classification, this project demonstrates Pattern Alignment by bridging the gap between specific user intents and item attributes.

Instead of a standard e-commerce filter, this engine computes optimal party compositions for tactical RPGs. It features a custom **Weighted Similarity Algorithm** that evaluates user input against a database of character attributes. 
* **Primary Alignment:** Matches core Roles (DPS, Support, Healer) with a high-weight score.
* **Secondary Alignment:** Matches Damage Types (Reality, Mental) with a secondary-weight score.

The algorithm dynamically calculates a total Similarity Score and sorts the recommended output based on absolute tactical precision.

**Author:** Jomarie Salvio Tijada

## How to Run

**Prerequisites:**
Ensure you have Python 3.x installed on your system. No external libraries or datasets are required for this foundational logic engine.

**Execution:**
Run the following command in your terminal to initialize the recommendation engine and input your preferred tactical parameters:
```bash
python recommender_engine.py