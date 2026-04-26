import random

# Select the number of roles passed in
def selectRoles(times):
  while len(listOfRoles) < times:
    role = random.randint(0, len(potentialRoles) - 1)
    if (potentialRoles[role] not in listOfRoles) and (potentialRoles[role]
                                                      not in listOfEnemies):
      listOfRoles.append(potentialRoles[role])

# Select the number of enemy roles passed in
def selectEnemies(wtimes):
  while len(listOfEnemies) < wtimes:
    wolf = random.randint(0, len(potentialEnemies) - 1)
    if potentialEnemies[wolf] not in listOfEnemies:
      listOfEnemies.append(potentialEnemies[wolf])
    # The Alpha Wolf requires one more werewolf to be selected
    if "Alpha Wolf" in listOfEnemies:
      wtimes = enemyCount + 1

# Lists of non-enemy roles from each game, roles are repeated to give a weighting for certain roles
onuwRoles = [
    "Doppelganger", "Mason1", "Mason2", "Seer", "Robber", "Troublemaker",
    "Drunk", "Insomniac", "Villager1", "Villager2", "Villager3", "Tanner",
    "Hunter", "Tanner", "Seer", "Robber", "Troublemaker", "Seer", "Robber",
    "Troublemaker", "Doppelganger", "Robber", "Doppelganger", "Robber",
    "Tanner", "Seer", "Hunter", "Seer", "Insomniac", "Doppelganger", "Robber",
    "Troublemaker"
]
onuwdRoles = [
    "Sentinel", "Apprentice Seer", "Paranormal Investigator", "Witch",
    "Village Idiot", "Revealer", "Curator", "Bodyguard", "Apprentice Seer",
    "Witch", "Village Idiot", "Revealer", "Witch", "Witch", "Apprentice Seer",
    "Revealer", "Bodyguard", "Apprentice Seer", "Paranormal Investigator",
    "Witch", "Revealer", "Witch", "Village Idiot", "Curator"
]
onuvRoles = [
    "Copycat", "Doppelganger", "Diseased", "Cupid", "Instigator", "Priest",
    "Assassin", "Apprentice Assassin", "Marksman", "Pickpocket", "Gremlin",
    "Copycat", "Priest", "Marksman", "Pickpocket", "Gremlin"
]
onuaRoles = [
    "Oracle", "Psychic", "Rascal", "Exposer", "Blob", "Mortician", "Psychic",
    "Rascal", "Exposer", "Oracle", "Psychic", "Rascal", "Exposer", "Mortician", 
    "Oracle"
]
onub1Roles = [
    "Aura Seer", "Prince"
]
onub2Roles = [
    "Apprentice Tanner", "Thing", "Beholder"
]
onub3Roles = [
    "Nostradamus", "Empath", "Nostradamus"
]

# Lists of roles that have certain attributes, used to assess the selected list
difficult = [
    "Doppelganger", "Minion", "Robber", "Paranormal Investigator", "Witch", 
    "Copycat", "Renfield", "Apprentice Assassin", "Groob", "Zerb", "Leader", 
    "Cursed", "Apprentice Tanner", "Squire", "Nostradamus"
]
informative = [
    "Doppelganger", "Seer", "Robber", "Insomniac", "Apprentice Seer",
    "Paranormal Investigator", "Witch", "Revealer", "Copycat", "Marksman",
    "Psychic", "Exposer", "Beholder", "Nostradamus"
]
confusing = [
    "Robber", "Troublemaker", "Drunk", "Witch", "Village Idiot", "Pickpocket",
    "Gremlin", "Rascal"
]
unhelpful = [
    "Tanner", "Assassin", "Apprentice Assassin", "Apprentice Tanner",
    "Synthetic Alien", "Blob", "Mortician", "Minion", "Squire"
]

# List of enemy roles from each game, roles are repeated to give a weighting
werewolves = [
    "Werewolf1", "Werewolf2", "Minion", "Werewolf1", "Werewolf2", "Werewolf1",
    "Werewolf2", "Werewolf1", "Werewolf2", "Werewolf1"
]
daybreakWolves = [
    "Alpha Wolf", "Mystic Wolf", "Dream Wolf", "Alpha Wolf", "Mystic Wolf",
    "Alpha Wolf", "Mystic Wolf", "Alpha Wolf", "Dream Wolf", "Mystic Wolf",
    "Mystic Wolf", "Alpha Wolf"
]
vampires = [
  "Vampire", "Master", "Count", "Vampire", "Vampire", "Count"
]
aliens = [
    "Alien1", "Alien2", "Synthetic Alien", "Groob", "Zerb", "Alien1", "Alien1",
    "Alien2"
]

# Non alien team roles that only work if aliens are the enemy team
extraAlienRoles = ["Synthetic Alien", "Cow", "Leader", "Cow"]

# Get user input for number of players
players = int(input("How many players are there? "))

classic = False
daybreak = False
vampire = False
alien = False
bonus1 = False
bonus2 = False
bonus3 = False

# Get user input for which game sets to use
if input("Classic? y/n: ") == "y":
  classic = True
if input("Daybreak? y/n: ") == "y":
  daybreak = True
if input("Vampire? y/n: ") == "y":
  vampire = True
if input("Alien? y/n: ") == "y":
  alien = True
if input("Bonus pack 1? y/n: ") == "y":
  bonus1 = True
if input("Bonus pack 2? y/n: ") == "y":
  bonus2 = True
if input("Bonus pack 3? y/n: ") == "y":
  bonus3 = True
  aliens.append("Body Snatcher")
  aliens.append("Body Snatcher")

# Loop for each round of selection
repeat = True
while repeat:
  # Each loop reset the lists to be chosen from and input into
  listOfRoles = [] # Will hold the final list of selected non enemy team roles
  listOfEnemies = [] # Will hold the final list of selected enemy team roles
  potentialRoles = [] # Will hold the non enemy team roles to be selected from this round
  potentialEnemies = [] # Will hold the enemy team roles to be selected from this round

  # Set up potentialRoles given the game sets chosen
  if classic:
    for i in onuwRoles:
      potentialRoles.append(i)
  if daybreak:
    for i in onuwdRoles:
      potentialRoles.append(i)
  if vampire:
    for i in onuvRoles:
      potentialRoles.append(i)
  if alien:
    for i in onuaRoles:
      potentialRoles.append(i)
  if bonus1:
    for i in onub1Roles:
      potentialRoles.append(i)
  if bonus2:
    for i in onub2Roles:
      potentialRoles.append(i)
  if bonus3:
    for i in onub3Roles:
      potentialRoles.append(i)

  # The user chooses an enemy type, or selects random
  enemyOption = input(
      "Werewolves (w), vampires (v), aliens (a), or random (r)? ")
  
  # If random was chosen, randomly select an enemy type, taking into account the game sets selected
  if enemyOption == "r":
    enemyType = ""
    while enemyType == "":
      num = random.randint(0, 3)
      if (num == 0 or num == 1) and (classic or daybreak):
        enemyType = "w"
      elif num == 2 and vampire:
        enemyType = "v"
      elif num == 3 and alien:
        enemyType = "a"
  else:
    enemyType = enemyOption
  
  # Given the selected enemy type, set up potentialEnemies, and add any extra roles into potentialRoles
  if enemyType == "w":
    value = 115 / 378
    if classic:
      for j in werewolves:
        potentialEnemies.append(j)
      potentialRoles.append("Minion")
    if daybreak:
      for j in daybreakWolves:
        potentialEnemies.append(j)
    if bonus1:
      potentialRoles.append("Cursed")
    if bonus2:
      potentialRoles.append("Squire")
  elif enemyType == "v":
    value = 2 / 7
    potentialEnemies = vampires
    potentialRoles.append("Renfield")
    for r in onuvRoles:
      potentialRoles.append(r)
  elif enemyType == "a":
    value = 2.5 / 7
    potentialEnemies = aliens
    for r in extraAlienRoles:
      potentialRoles.append(r)
    for r in onuaRoles:
      potentialRoles.append(r)
    for r in extraAlienRoles:
      potentialRoles.append(r)

  cards = players + 3

  # Calculate how many cards selected should be enemies
  if players <= 4:
    enemyCount = 2
  else:
    enemyCount = (cards * value) // 1
  if enemyCount > len(potentialEnemies):
    enemyCount = len(potentialEnemies)

  etimes = enemyCount

  # Select the enemies
  selectEnemies(etimes)

  # Remove roles from the selected list that do not work given the lack of another role
  while ("Groob" in listOfEnemies and "Zerb" not in listOfEnemies) or (
      "Zerb" in listOfEnemies and "Groob" not in listOfEnemies):
    if "Groob" in listOfEnemies:
      listOfEnemies.remove("Groob")
    if "Zerb" in listOfEnemies:
      listOfEnemies.remove("Zerb")
    # Select more enemies to account for the ones removed
    selectEnemies(etimes)

  times = cards - enemyCount

  selectRoles(times)

  # Remove roles from the selected list that do not work given the lack of another role, 
  # selecting more roles to account for the ones removed
  while ((("Mason1" in listOfRoles and "Mason2" not in listOfRoles) or
          ("Mason2" in listOfRoles and "Mason1" not in listOfRoles))
         or ("Priest" in listOfRoles and not (("Vampire" in listOfEnemies) or
                                              ("Count" in listOfEnemies) or
                                              ("Master" in listOfEnemies) or
                                              ("Renfield" in listOfRoles) or
                                              ("Diseased" in listOfRoles) or
                                              ("Cupid" in listOfRoles) or
                                              ("Instigator" in listOfRoles)))
         or ("Marksman" in listOfRoles and not (
             ("Vampire" in listOfEnemies) or ("Count" in listOfEnemies) or
             ("Master" in listOfEnemies) or ("Renfield" in listOfRoles) or
             ("Diseased" in listOfRoles) or ("Cupid" in listOfRoles) or
             ("Instigator" in listOfRoles) or ("Assassin" in listOfRoles) or
             ("Apprentice Assassin" in listOfRoles)))
         or ("Pickpocket" in listOfRoles and not (
             ("Vampire" in listOfEnemies) or ("Count" in listOfEnemies) or
             ("Master" in listOfEnemies) or ("Renfield" in listOfRoles) or
             ("Diseased" in listOfRoles) or ("Cupid" in listOfRoles) or
             ("Instigator" in listOfRoles) or ("Assassin" in listOfRoles) or
             ("Apprentice Assassin" in listOfRoles)))
         or ("Beholder" in listOfRoles
             and not (("Seer" in listOfRoles) or
                      ("Apprentice Seer" in listOfRoles)))):
    while ("Mason1" in listOfRoles and "Mason2" not in listOfRoles) or (
        "Mason2" in listOfRoles and "Mason1" not in listOfRoles):
      if "Mason1" in listOfRoles:
        listOfRoles.remove("Mason1")
      if "Mason2" in listOfRoles:
        listOfRoles.remove("Mason2")
      selectRoles(times)
    while "Priest" in listOfRoles and not (("Vampire" in listOfEnemies) or
                                           ("Count" in listOfEnemies) or
                                           ("Master" in listOfEnemies) or
                                           ("Renfield" in listOfRoles) or
                                           ("Diseased" in listOfRoles) or
                                           ("Cupid" in listOfRoles) or
                                           ("Instigator" in listOfRoles)):
      listOfRoles.remove("Priest")
      selectRoles(times)
    while "Marksman" in listOfRoles and not (
        ("Vampire" in listOfEnemies) or ("Count" in listOfEnemies) or
        ("Master" in listOfEnemies) or ("Renfield" in listOfRoles) or
        ("Diseased" in listOfRoles) or ("Cupid" in listOfRoles) or
        ("Instigator" in listOfRoles) or ("Assassin" in listOfRoles) or
        ("Apprentice Assassin" in listOfRoles)):
      listOfRoles.remove("Marksman")
      selectRoles(times)
    while "Pickpocket" in listOfRoles and not (
        ("Vampire" in listOfEnemies) or ("Count" in listOfEnemies) or
        ("Master" in listOfEnemies) or ("Renfield" in listOfRoles) or
        ("Diseased" in listOfRoles) or ("Cupid" in listOfRoles) or
        ("Instigator" in listOfRoles) or ("Assassin" in listOfRoles) or
        ("Apprentice Assassin" in listOfRoles)):
      listOfRoles.remove("Pickpocket")
      selectRoles(times)
    while "Beholder" in listOfRoles and not (
        ("Seer" in listOfRoles) or ("Apprentice Seer" in listOfRoles)):
      listOfRoles.remove("Beholder")
      selectRoles(times)

  # Display the selected roles
  print("\n")
  for k in listOfEnemies:
    print(k)
  for l in listOfRoles:
    print(l)

  print("\n")

  # Assess the list of selected roles based on 
  # - difficulty - Roles that are considered more difficult to play
  # - information - Roles that enable a player to look at cards
  # - confusion - Roles that cause cards to be swapped
  # - unhelpfulness - Roles that are not necessarily on the village team
  # The attributes are calculated as a percentage of the list length
  # Some roles give extra points in some categories
  # Each attribute has a range which is "good" and a range that is "bad"
  # The value of each attribute and whether it is "good" or "bad" is displayed

  counter = 0
  for m in listOfEnemies:
    if m in difficult:
      counter = counter + 1
  for n in listOfRoles:
    if n in difficult:
      counter = counter + 1
    if n == "Diseased" or n == "Oracle":
      counter = counter + 0.5
    if n == "Doppelganger":
        counter = counter + 1
  if "Body Snatcher" in listOfEnemies:
    counter = counter + 1
  difficulty = counter / cards * 100
  quality = "bad"
  if difficulty >= 0 and difficulty <= 72:
    quality = "good"
  print("Difficulty: ", int(difficulty), "%", "(", quality, ")")

  counter = 0
  for n in listOfRoles:
    if n in informative:
      counter = counter + 1
    if n in ["Seer", "Paranormal Investigator", "Psychic"]:
      counter = counter + 0.5
    if n == "Oracle":
      counter = counter + 0.2
    if n == "Exposer" or (n == "Beholder" and "Seer" in listOfRoles
                          and "Apprentice Seer" in listOfRoles):
      counter = counter + 1
    if n == "Rascal":
      counter = counter + 0.4
    if n == "Leader":
      counter = counter + 0.5
  information = counter / cards * 100
  quality = "bad"
  if information >= 28 and information <= 88:
    quality = "good"
  print("Information: ", int(information), "%", "(", quality, ")")

  counter = 0
  for n in listOfRoles:
    if n in confusing:
      counter = counter + 1
  if "Village Idiot" in listOfRoles:
    counter = counter + players - 3
  if "Rascal" in listOfRoles:
    counter = counter + (players + 1) / 5 - 1
  if "Alpha Wolf" in listOfEnemies:
    counter = counter + 1
  if "Body Snatcher" in listOfEnemies:
    counter = counter + 1
  confusion = counter / cards * 100
  quality = "bad"
  if confusion >= 0 and confusion <= 88:
    quality = "good"
  print("Confusion: ", int(confusion), "%", "(", quality, ")")

  counter = 0
  for n in listOfRoles:
    if n in unhelpful:
      counter = counter + 1
    if n in [
        "Tanner", "Apprentice Tanner", "Minion", "Squire", "Synthetic Alien"
    ]:
      counter = counter + 1
    if n in ["Cursed", "Renfield", "Nostradamus", "Paranormal Investigator", "Doppelganger", "Copycat"]:
      counter = counter + 0.5
  unhelpfulness = counter / cards * 100
  quality = "bad"
  if unhelpfulness >= 0 and unhelpfulness <= 36:
    quality = "good"
  print("Unhelpfulness: ", int(unhelpfulness), "%", " (", quality, ")")

  print("\n")

  # Select which background sound / music should play during the round
  soundList = [
      "Crickets", "Cards", "Upbeat", "Disco", "Rock", "Pop", "Dramatic",
      "Fantasy", "Fantasy", "Horror", "Spaghetti", "Tense", "Southern rock", 
      "50s romp"
  ]
  if enemyType == "w":
    soundList.append("Wolves")
  if enemyType == "a":
    soundList.append("Alien")
  soundNum = random.randint(0, len(soundList) - 1)
  print("Music: " + soundList[soundNum])
  print("\n")
  print("\n")