def adapt_lesson(title, objective, content):
    """Propositions préenregistrées : aucune API IA n'est appelée."""
    core = content.strip()
    return {
        "Explication simplifiée": f"{title} : {core} Imagine que tu partages quelque chose en parts de même taille.",
        "Explication détaillée": f"Objectif : {objective}\n\n{core} Une fraction s'écrit avec un numérateur (parts considérées) et un dénominateur (nombre total de parts égales).",
        "Résumé essentiel": f"À retenir : une fraction représente une ou plusieurs parts égales d'un tout. Exemple : 1/4 signifie une part parmi quatre parts égales.",
        "Exemple concret": "Une pizza est partagée en 4 parts égales. Si tu prends une part, tu prends 1/4 de la pizza.",
        "Script de lecture orale": f"Écoutons et répétons. {core} Retenons l'idée importante : les parts doivent être égales.",
        "Questions de compréhension": "1. Que représente le nombre du bas ?\n2. Combien de parts égales y a-t-il dans un quart ?\n3. Quelle fraction représente deux parts sur quatre ?",
        "Exercices progressifs": "Niveau 1 : reconnaître 1/4 sur un dessin.\nNiveau 2 : identifier 2/4.\nNiveau 3 : expliquer pourquoi les parts doivent être égales."
    }
