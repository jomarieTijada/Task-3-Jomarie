def run_synergy_recommender():
    # Knowledge
    character_database = {
        "Centurion": {"role": "DPS", "damage": "Reality", "afflatus": "Beast"},
        "An-an Lee": {"role": "Support", "damage": "Reality", "afflatus": "Plant"},
        "Melania": {"role": "DPS", "damage": "Mental", "afflatus": "Beast"},
        "Tooth Fairy": {"role": "Healer", "damage": "Mental", "afflatus": "Star"},
        "Sonetto": {"role": "Support", "damage": "Reality", "afflatus": "Mineral"},
        "Bkornblume": {"role": "Support", "damage": "Reality", "afflatus": "Plant"}
    }

    print("--- Tactical Synergy AI Recommender ---")
    print("Initialize party composition parameters.\n")

    pref_role = input("Target Role (DPS, Support, Healer): ").strip().title()
    pref_damage = input("Damage Synergy (Reality, Mental): ").strip().title()

    print("\nCalculating pattern alignment...")
    
    recommendations = []

    # Matching
    for character, attributes in character_database.items():
        similarity_score = 0
        
        # weight
        if attributes["role"] == pref_role:
            similarity_score += 2  #Heavy
        if attributes["damage"] == pref_damage:
            similarity_score += 1  #Light

        # Appending
        if similarity_score > 0:
            recommendations.append((character, similarity_score, attributes))

    # Sort
    recommendations.sort(key=lambda x: x[1], reverse=True)

    print("\n--- Optimal Character Pairings ---")
    if not recommendations:
        print("No units match your current algorithmic parameters.")
    else:
        for char, score, attrs in recommendations:
        
            print(f">> {char} | Similarity Score: {score}/3")
            print(f"   Attributes: {attrs['role']}, {attrs['damage']}, {attrs['afflatus']}\n")

if __name__ == "__main__":
    run_synergy_recommender()