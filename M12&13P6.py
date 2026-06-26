#Problem 6
#Load 10 player names and batting averages into a dictionary.
#Print the dictionary contents in two columns.

def load_players(file_name):
  players = {}

  with open(file_name, "r") as player_file:
    for line in player_file:
      player_data = line.strip().split(",")
      name = player_data[0].strip()
      average = float(player_data[1])
      players.update({name:average})

  return players

def display_players(players):
  print("\nPlayer Batting Averages")
  for name, average in players.items():
    print(f'{name:<15}{average:.3f}')


batting_averages = load_players("players.txt")
display_players(batting_averages)
