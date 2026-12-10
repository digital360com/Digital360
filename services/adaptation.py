def get_next_activity(is_correct, current_level=1):
    if is_correct:
        return {"decision":"progression","message":"Réponse correcte : proposer un exercice d'approfondissement.","next_level":min(current_level+1,3)}
    return {"decision":"remediation","message":"Difficulté observée : proposer une explication visuelle et un exercice plus accessible.","next_level":max(current_level-1,1)}
