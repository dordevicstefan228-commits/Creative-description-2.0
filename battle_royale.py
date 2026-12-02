import random


def simulate_match(total_players=100):
    alive = total_players
    round_num = 1

    print(f"=== Eagle Strike Battle Royale | Players: {alive} ===")

    while alive > 1:
        has_vehicle = random.choice([True, False])
        rotation_note = (
            "uses a vehicle for faster rotation"
            if has_vehicle
            else "rotates on foot"
        )

        eliminated = random.randint(10, min(30, alive - 1))
        alive -= eliminated

        print(
            f"Round {round_num}: Squad {rotation_note} | "
            f"Eliminated: {eliminated} | Remaining: {alive}"
        )
        round_num += 1

    print(f"\nWinner (#1): Player from Eagle Strike squad!")


if __name__ == "__main__":
    simulate_match(100)
