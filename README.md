# OneNightUltimate-Randomiser
A randomiser for selecting roles in the One Night Ultimate Werewolf series of games

The python script OneNightUltimateRandomiser.py can be run to randomly select roles for rounds of a game of One Night Ulimate Werewolf. 
It includes all roles from One Night Ultimate Werewolf, One Night Ulimate Werewolf Daybreak, One Night Ultimate Vampire, One Night Ultimate Alien and Bonus Packs 1, 2 and 3.

The script uses console input to get the number of players and which games should be included in the selection. 
Each round it asks for which enemy type to use in the round, or whether this should be selected randomly. 
It then selects the number of roles needed for the round, ensuring it does not include roles that require another role to be present to function if that other role is not present.

The list of roles is then assessed based on a number of attributes:
- Difficulty - Roles that are considered more difficult to play
- Information - Roles that enable a player to look at cards
- Confusion - Roles that cause cards to be swapped
- Unhelpfulness - Roles that are not necessarily on the village team
The attributes are calculated as a percentage of the list length, and each attribute has a range which is "good" and a range that is "bad".

The script also randomly selects which background sound / music to use, from the list in the One Night app.

## To do:
Make the script read in the roles for each game from text files with the weighting for each role listed, for easier customisation and maintenance.
