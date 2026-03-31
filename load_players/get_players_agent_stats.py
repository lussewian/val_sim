import vlrdevapi as vlr

# Get all-time agent stats
stats = vlr.players.agent_stats(player_id=123)

print("Agent Statistics:")
for s in stats:
    if s.agent:
        print(f"\n{s.agent}:")
        print(f"  Usage: {s.usage_count} times ({s.usage_percent * 100:.1f}%)" if s.usage_percent else "")
        print(f"  Rating: {s.rating}")
        print(f"  ACS: {s.acs}")
        print(f"  K/D: {s.kd}")