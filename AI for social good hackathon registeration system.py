
hackathon_domains = ["Healthcare", "Education", "Environment", "Women Safety", "Accessibility"]


hackathon_rules = ("Max team size: 4", "Duration: 48 hours", "Eligibility: Students only")


registered_participants = set()


team_registry = {}


def register_team(team_name, domain, members):
    if domain not in hackathon_domains:
        print("Invalid domain! Choose from the available domains.")
        return
    if len(members) > 4:
        print("Team exceeds max size!")
        return
    if any(member in registered_participants for member in members):
        print("One or more participants are already registered!")
        return


    for member in members:
        registered_participants.add(member)


    team_registry[team_name] = {"domain": domain, "members": members}
    print(f"Team {team_name} registered successfully!\n")


register_team("TeamA", "Healthcare", ["S101", "S102", "S103"])
register_team("TeamB", "Education", ["S104", "S105"])
register_team("TeamC", "Healthcare", ["S101", "S106"])  # Duplicate S101


print("\nAll Registered Teams:")
for team, info in team_registry.items():
    print(f"{team}: Domain = {info['domain']}, Members = {info['members']}")
