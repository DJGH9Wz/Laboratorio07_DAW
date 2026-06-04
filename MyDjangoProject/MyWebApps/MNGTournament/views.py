from django.http import JsonResponse
# Importamos en singular si así los nombraste en tus archivos class
from .models.Team import Team
from .models.Player import Player

# =========================================================
# VISTA 1: Retorna la lista de Equipos en JSON
# =========================================================
def list_teams_json(request):
    teams_queryset = Team.objects.all()
    teams_list = []
    
    for team in teams_queryset:
        teams_list.append({
            "id": team.id,
            "teamName": team.teamName,
            "logourl": team.logoUrl,  # ⚠️ ¡AQUÍ! Cambiado team.logourl por team.logoUrl
            "status": team.status,
        })
    return JsonResponse(teams_list, safe=False)
# =========================================================
# VISTA 2: Retorna la lista de Jugadores con su relación
# =========================================================
def list_players_json(request):
    # Usamos Player en singular
    players_queryset = Player.objects.all()
    players_list = []
    
    for player in players_queryset:
        # Nota: Asegúrate de si tu atributo de llave foránea se llama teams_id o team
        # Si da error en player.teams_id, cámbialo por player.team
        team_data = None
        if hasattr(player, 'teams_id') and player.teams_id:
            team_data = {"id": player.teams_id.id, "teamName": player.teams_id.teamName}
        elif hasattr(player, 'team') and player.team:
            team_data = {"id": player.team.id, "teamName": player.team.teamName}

        players_list.append({
            "id": player.id,
            "gamertag": player.gamertag,
            "email": player.email,
            "rank": player.rank,
            "team": team_data
        })
    return JsonResponse(players_list, safe=False)