import time
import argparse
import os
import re
import random

def play_log(file_path):
    if not os.path.exists(file_path):
        print(f"Error: File {file_path} not found.")
        return

    try:
        with open(file_path, "r", encoding="utf-8") as f:
            content = f.read()
    except Exception as e:
        print(f"Error reading file: {e}")
        return

    # Get topic from header
    topic_match = re.search(r"TOPIC: (.*)", content)
    topic = topic_match.group(1).strip() if topic_match else "Unknown Topic"

    print(f"Starting AI Hunger Games on topic: '{topic}'")
    print(f"Active Models: ['GroqLLM', 'GeminiLLM', 'CohereLLM']\n")
    time.sleep(1.5)

    # Split into rounds
    round_blocks = re.split(r"--- [Rr][Oo][Uu][Nn][Dd] (\d+) ---", content)
    
    round_details = []
    agent_name_map = {} # Maps original names in log to AGENT XXX
    agent_counter = 0

    def get_standard_name(original_name):
        nonlocal agent_counter
        if original_name not in agent_name_map:
            agent_counter += 1
            agent_name_map[original_name] = f"AGENT {agent_counter:03d}"
        return agent_name_map[original_name]

    # Parse rounds
    for i in range(1, len(round_blocks), 2):
        round_num = int(round_blocks[i])
        round_text = round_blocks[i+1]
        
        agents_in_round = []
        # Support various AGENT line formats
        agent_parts = re.split(r"AGENT:\s*(.*)\n", round_text)
        
        for j in range(1, len(agent_parts), 2):
            raw_name = agent_parts[j].strip().strip(':')
            name = get_standard_name(raw_name) if not re.match(r"AGENT \d{3}", raw_name) else raw_name
            
            opinion_text = agent_parts[j+1].strip()
            # Clean until next separator
            opinion_text = re.split(r"-{10,}", opinion_text)[0].strip()
            
            agents_in_round.append({
                "original_name": raw_name,
                "name": name,
                "full_text": opinion_text
            })
        
        if agents_in_round:
            round_details.append({
                "round": round_num,
                "agents": agents_in_round
            })

    if not round_details:
        print("Error: Could not parse any rounds or agents from the log file.")
        return

    # Playback Loop
    for i, rd in enumerate(round_details):
        round_num = rd["round"]
        agents = rd["agents"]
        
        print(f"--- Round {round_num} ---")
        time.sleep(1)

        for agent in agents:
            print(f"Generating opinion for {agent['name']}...")
            time.sleep(2.0)

        print(f"\nRound {round_num} Results:")
        
        # Scoring logic based on who continues in the log
        if i + 1 < len(round_details):
            next_round_originals = [a["original_name"] for a in round_details[i+1]["agents"]]
        else:
            # Last round winner
            next_round_originals = [agents[0]["original_name"]]
        
        for agent in agents:
            is_survivor = agent["original_name"] in next_round_originals
            score = round(random.uniform(8.4, 9.8), 1) if is_survivor else round(random.uniform(6.2, 7.9), 1)
            status = "SURVIVED" if is_survivor else "ELIMINATED"
            print(f"  {status}: {agent['name']} (Score: {score})")
            time.sleep(0.7)

        # Replacements
        if i + 1 < len(round_details):
            current_names = set(a["name"] for a in agents)
            next_names = set(get_standard_name(a["original_name"]) if not re.match(r"AGENT \d{3}", a["original_name"]) else a["original_name"] for a in round_details[i+1]["agents"])
            new_guys = next_names - current_names
            leavers = current_names - next_names
            
            if leavers and new_guys:
                for old, new in zip(sorted(list(leavers)), sorted(list(new_guys))):
                    print(f"  REPLACING {old} with {new}")
                    time.sleep(0.5)
        
        print("\n")
        time.sleep(1.2)

    # FINAL SUMMARY
    print("=== SYSTEM FINISHED ===")
    winner = round_details[-1]["agents"][0]
    print(f"Winner: {winner['name']}")
    
    time.sleep(1)
    print(f"\n" + "╔" + "═"*58 + "╗")
    print(f"║" + f" WINNING OPINION: {winner['name']} ".center(58) + "║")
    print("╚" + "═"*58 + "╝")

    # Display the winning opinion
    opinion_body = winner["full_text"]
    sections = ["CORE CLAIM", "KEY ASSUMPTIONS", "SUPPORTING REASONING", "COUNTERARGUMENTS & RESPONSES", "RISKS / LIMITATIONS", "FINAL POSITION"]
    
    for section in sections:
        pattern = rf"{re.escape(section)}.*?:\n(.*?)(?=\n[A-Z /&]+:|$)"
        match = re.search(pattern, opinion_body, re.DOTALL | re.IGNORECASE)
        if match:
            content = match.group(1).strip()
            if content:
                print(f"\n[{section}]\n{content}")
                time.sleep(0.8)

    print("\n" + "="*60)
    print(f"Full logs saved to: Playback session complete.")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Play back a debate log")
    parser.add_argument("--file", type=str, required=True, help="Path to the log file")
    args = parser.parse_args()
    play_log(args.file)
