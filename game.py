
# ============================================================
# THE GAMING JOURNEY
# A choose-your-own-adventure game about gender and gaming
# ============================================================

import textwrap

# ------------------------------------------------------------
# GAME SYSTEM
# ------------------------------------------------------------

def line():
    print("\n" + "=" * 65 + "\n")


def story(text):
    print("\n" + textwrap.fill(text, width=65))


def pause():
    input("\nPress ENTER to continue...")


def choose(question, options):
    """Displays numbered options and returns the selected number."""
    print("\n" + question)

    for number, option in enumerate(options, 1):
        print(f"{number}. {option}")

    while True:
        answer = input("\nYour choice: ")

        if answer.isdigit():
            answer = int(answer)
            if 1 <= answer <= len(options):
                return answer

        print(f"Please enter a number between 1 and {len(options)}.")


def research_links(description, links):
    """Displays optional real-world research after a scene."""
    line()
    print("WANT TO EXPLORE THE REAL-WORLD CONTEXT?")
    story(description)

    for title, url in links:
        print(f"\n{title}")
        print(url)

    print("\nThese resources are optional.")
    print("You can read them now or continue the story.")
    pause()


def exit_question():
    return choose(
        "Do you want to continue your journey with video games?",
        ["Continue", "I'd rather leave gaming behind."]
    )


def ending(title, description, reflection):
    line()
    print("ENDING: " + title.upper())
    line()
    story(description)
    print("\nREFLECTION")
    story(reflection)
    line()
    print("THE END")
    print("Thank you for playing!")


# ------------------------------------------------------------
# PLAYER VARIABLES
# ------------------------------------------------------------

player = {
    "confidence": 0,
    "belonging": 0,
    "passion": 0,
    "development_interest": 0,
    "brother_relationship": 0,
    "genres": [],
    "first_genre": None,
    "continued": True,
    "college_reaction": None,
}


# ------------------------------------------------------------
# ENDINGS FOR LEAVING AT DIFFERENT LIFE STAGES
# ------------------------------------------------------------

def childhood_ending():
    ending(
        "A Different Kind of Childhood",
        "As the years pass, video games gradually become less "
        "important to you. You find other hobbies, make friends, "
        "and discover new interests. Every once in a while, you "
        "remember those afternoons watching your dad play "
        "Skyrim or sharing a controller with your brother. "
        "You don't regret moving on. There are many ways to enjoy "
        "your life, and gaming doesn't have to be one of them. ",
        "Your relationship with video games was shaped by your "
        "experiences, and although you no longer play, you're happy. "
    )


def middle_school_ending():
    ending(
        "Growing Apart",
        "High school brings new friends, interests, and "
        "responsibilities. Video games become a distant memory. "
        "You still occasionally hear about new releases, and "
        "sometimes you watch your brother play, but you no longer "
        "feel the need to participate yourself. You have a full "
        "life outside gaming, and you're happy with that.",
    )


def high_school_ending():
    ending(
        "On Your Own Terms",
        "You decide that 'gaming' isn't something you want to "
        "pursue right now. You have other priorities, friendships, "
        "and interests. You might occasionally watch a playthrough "
        "or pick up a game, but you no longer feel pressure to "
        "prove that you belong. ",
        "You don't owe gaming culture your participation. "
        "The problem isn't that you chose to leave; it's that "
        "people and communities can make others feel unwelcome."
    )


def college_ending():
    ending(
        "A Life Beyond the Screen",
        "You finish college and begin building a life that has "
        "little to do with the gaming industry. You still enjoy "
        "the occasional game, but you don't pursue game development "
        "or try to become part of gaming culture.",
        "You can appreciate video games without making them "
        "your identity or career. Your decision is your own."
    )


# ------------------------------------------------------------
# INTRODUCTION
# ------------------------------------------------------------

def introduction():
    line()
    print("THE GAMING JOURNEY")
    print("A Choose-Your-Own-Adventure Story")
    line()

    story(
        "You are a young girl growing up in a world where "
        "video games are becoming an increasingly important "
        "part of everyday life. You love the cool characters, "
        "interesting worlds, and the feeling of discovering "
        "something new. But as you grow older, you begin to "
        "notice that not everyone thinks gaming is meant for you."
    )

    story(
        "This is your story. The choices you make will shape "
        "your relationship with video games, the people around "
        "you, and how you see yourself."
    )

    print("\nThere are no right or wrong endings.")
    pause()


# ------------------------------------------------------------
# CHAPTER 1: CHILDHOOD
# ------------------------------------------------------------

def childhood():

    line()
    print("CHAPTER 1: WHERE IT BEGAN")
    line()

    story(
        "It's a Saturday afternoon. You're sitting in the living "
        "room with your family. Your dad is playing Skyrim on "
        "the television. Your mom is sitting next to you while "
        "you watch the story unfold."
    )

    story(
        "Your dad has been playing for nearly an hour. "
        "You don't understand everything thats happening, but you "
        "love watching him use magic, pick locks, ride his horse "
        "along the clif faces and explore the world."
    )

    story(
        "Your mom marvels about how far video games have come. "
        "When she was younger, her favorite was Centipede. "
        "She laughs, remembering how good she used to be, discribing "
        "the semi circle of kids that would gather around her."
    )

    story(
        "Your brother comes in from the other room, controller in hand, "
        "asking if you want to play something together."
    )

    choice = choose(
        "What do you do?",
        [
            "Go with your brother, its been a while since you "
            "distroyed him at mario cart. ",
            "Keep watching your dad, he's about to kill a dragon.",
            "Ask your mother more about her old arcade games."
        ]
    )

    if choice == 1:
        player["passion"] += 2
        player["brother_relationship"] += 1
        story(
            "Your brother hands you a controller. You're great at "
            "racing games, but when it comes to street fighting games "
            "you have to admit, he's maybe a bit better. "
            "He laughs when you click the wrong button and fall of the map. "
            "Eventually you two tie, guess he's gotten better. But you'll get "
            "him next time."
        )

    elif choice == 2:
        player["passion"] += 1
        story(
            "You sit beside your dad and watch him battle the dragon. "
            "He tells you about the first time he played this game. You find yourself "
            "getting mesmerized by the open world and expansive story."
        )

    else:
        player["passion"] += 1
        story(
            "Your mom tells you about the arcade, the sounds, "
            "lining up quarters to save your game, "
            "and the excitement of getting a high score. "
            "She would get so frustrated with Donkey Kong but boy it was fun."
        )

    research_links(
        "Video game advertising was not always marketed "
        "primarily toward boys. Research examines how advertising "
        "changed as the industry developed.",
        [
            (
                "Dudes, Boobs, and GameCubes: Video Game "
                "Advertising Enters Adolescence",
                "https://doi.org/10.1177/01634437231159533"
            )
        ]
    )

    # ---------------- GAMESTOP EXPLORATION ----------------

    line()
    print("THE GAMESTOP TRIP")
    line()

    story(
        "A few weeks later, your brother needs to buy a gift "
        "for his friend's birthday. Your mom takes the both of "
        "you to the mall where you visit the nearest GameStop "
        "in hopes of getting an exciting gift for the party."
    )

    story(
        "The shelves are covered in colorful game Discs, "
        "dynamic miniature figures, action packed posters, and "
        "other verious merchandise. "
        "You have never seen so many games in one place in your life."
    )

    visited = set()

    while True:

        options = [
            "Explore the game shelves.",
            "Look at the posters and merchandise.",
            "Browse the old video game magazines.",
            "See what your brother is doing.",
            "Find your mom and talk with her.",
            "Find your mom and brother and leave the store."
        ]

        choice = choose("Where would you like to go?", options)

        if choice == 1:
            visited.add("games")
            story(
                "You walk along the shelves, looking at all the "
                "different game disc covers. Some feature colorful "
                "cartoon characters, while others show soldiers, "
                "monsters, and dramatic battles. You wonder "
                "what all these games are like. "
                "You do recognize a few. Skylanders:Trapforce, "
                "Lego Dimensions, Minecraft, the classics."
            )

        elif choice == 2:
            visited.add("posters")
            story(
                "You look at the posters. A signed Star Wars Battle front "
                "poster. Aliens, monsters, heroic looking men "
                "in powerful uniforms carrying swords, "
                "guns, staffs, and all sorts of dangerous "
                "items that would intrigue any accedent prone child. "
                "Others show female spys, princesses/damsels and theifs. They don't wear uniforms, "
                "They wear tight leather, cropped tank tops, tights, heels, "
                "and swimsuts. Their wepons are whips, small 'elegent' swords "
                "or magic wands with frills. You don't really "
                "understand why all the guys get the cool stuff "
                "while the girls are stuck with whats left."
            )

        elif choice == 3:
            visited.add("magazines")
            story(
                "You discover a shelf full of older video game "
                "magazines. Curious, you pick one up and begin "
                "flipping through it."
            )

            story(
                "The advertisements are strange. Some feature "
                "women posed in sexualized ways, while others "
                "use sexual jokes to advertise video games. "
                "A women tied up on a bed. A game so easy even a girl could understand. "
                "Street fighter, but one of you is gonna get stuck with the. "
                "girl character. Something about a nude code next to an "
                "image of Lara Crofts clevage." 
            )

            story(
                "One advertisement seems especially uncomfortable. "
                "You quickly close the magazine. You feel confused "
                "and a little embarrassed. Your eyes water but you pull yourself "
                "together."
            )

            research_links(
                "The research below discusses how video game "
                "advertising increasingly targeted adolescent "
                "boys and used masculine and sexualized imagery. Also "
                "including images mentioned above",
                [
                    (
                        "Dudes, Boobs, and GameCubes",
                        "https://doi.org/10.1177/01634437231159533"
                    )
                ]
            )

            story(
                "You decide to put the magazine back. You don't "
                "really know what to make of what you saw."
            )

        elif choice == 4:
            visited.add("brother")
            story(
                "Your brother is talking to his friends about "
                "the games they play. You walk over and ask "
                "if you can join them."
            )

            story(
                "One of his friends looks at you and says, "
                "'Oh yea, this game is pretty cool, "
                "it has girlfriend mode, so you can play to!' "
            )

            story(
                "The others laugh. Your brother doesn't say "
                "anything. He doesn't seem to think much of it. "
                "All of them seem very ernest, like they're trying to help. "
                "Its very patronizing."
            )

            response = choose(
                "How do you react?",
                [
                    "Tell them you know how to play.",
                    "Laugh along, even though you don't find it funny.",
                    "Walk away and look at something else."
                ]
            )

            if response == 1:
                player["confidence"] += 1
                story(
                    "You insist that you can play just as well "
                    "without 'girlfirend mode'. They don't seem particularly "
                    "convinced, but you stand your ground."
                )

            elif response == 2:
                story(
                    "You laugh because everyone else is laughing. "
                    "You don't want to make things awkward."
                )

            else:
                player["confidence"] -= 1
                story(
                    "You walk away. Maybe they didn't mean anything "
                    "by it, but you don't feel like arguing."
                )

            research_links(
                "The phrase 'girlfriend mode' has been used in "
                "gaming culture to imply that women are less "
                "experienced players or need simplified gameplay. "
                "It reflects assumptions about who games are for.",
                [
                    (
                        "Dudes, Boobs, and GameCubes",
                        "https://doi.org/10.1177/01634437231159533"
                    )
                ]
            )

        elif choice == 5:
            story(
                "Your mother is looking through the shelves. "
                "She asks if you've found anything interesting."
            )

            response = choose(
                "What do you tell her?",
                [
                    "Tell her about a game you like.",
                    "Ask what games she used to play.",
                    "Tell her you're just looking around."
                ]
            )

            if response == 1:
                story(
                    "She smiles and asks you to show her. "
                    "She seems happy that you're interested."
                )
            elif response == 2:
                story(
                    "She tells you another story about playing "
                    "at the arcade. Dragon's Lair, Qubert, and "
                    "the other arcade games she mentions make her smile."
                )
            else:
                story(
                    "She nods and continues browsing."
                )

        elif choice == 6:
            break

    # ---------------- AFTER GAMESTOP ----------------

    line()

    story(
        "You find your mother. As you leave, she notices that "
        "something seems to be bothering you."
    )

    if "magazines" in visited:
        response = choose(
            "Your mother asks what's wrong. What do you say?",
            [
                "Tell her about the magazine advertisements.",
                "Say you're fine, but seem upset.",
                "Change the subject."
            ]
        )

        if response == 1:
            story(
                "You explain what you saw. Your mother listens "
                "carefully. She seems surprised that magazines "
                "aimed at video game audiences would contain "
                "those kinds of advertisements."
            )
            story(
                "She tells you that you did nothing wrong by "
                "being uncomfortable. She gives you a hug."
            )
            player["confidence"] += 1

        elif response == 2:
            story(
                "Your mother can tell something happened, "
                "but she doesn't push you. She tells you that "
                "you can talk to her whenever you want."
            )

        else:
            story(
                "You decide not to talk about it. Your mother "
                "doesn't force you to explain."
            )

        research_links(
            "The history of video game advertising is connected "
            "to wider questions about who the industry imagines "
            "its audience to be.",
            [
                (
                    "Dudes, Boobs, and GameCubes",
                    "https://doi.org/10.1177/01634437231159533"
                )
            ]
        )

    else:
        story(
            "You tell her you're fine. She smiles and takes "
            "your hand as the three of you head home."
        )

    pause()

    if exit_question() == 2:
        childhood_ending()
        return False

    return True


# ------------------------------------------------------------
# CHAPTER 2: MIDDLE SCHOOL
# ------------------------------------------------------------

def middle_school():

    line()
    print("CHAPTER 2: FINDING YOUR PLACE")
    line()

    story(
        "A few years have passed. You're in middle school now. "
        "Your interests are changing, and so are the people "
        "around you."
    )

    story(
        "You still remember playing games with your brother. "
        "Sometimes you play together, but other times you "
        "find yourself watching videos and playthroughs online."
    )

    story(
        "At school, a conversation about video games comes up. "
        "Some classmates talk about competitive shooters and "
        "their favorite multiplayer games."
    )

    choice = choose(
        "Do you want to get involved?",
        [
            "Join the conversation and talk about games you enjoy.",
            "Listen without saying much.",
            "Avoid the conversation."
        ]
    )

    if choice == 1:
        player["confidence"] += 1
        story(
            "You mention a game you like. Someone asks whether "
            "you actually play it or just watch other people."
        )

        response = choose(
            "What do you say?",
            [
                "Explain that watching games is enjoyable too.",
                "Try to prove that you are a serious player. ",
                "Laugh it off and change the subject."
            ]
        )

        if response == 1:
            player["confidence"] += 1
            story(
                "You explain that you enjoy the stories and "
                "worlds, even when you're not the one holding "
                "the controller."
            )
        elif response == 2:
            story(
                "You begin listing games you've played, hoping "
                "they'll take you seriously."
            )
        else:
            story(
                "You change the subject. You don't feel like "
                "having to defend what you enjoy."
            )

    elif choice == 2:
        story(
            "You listen to the conversation. You enjoy games, "
            "but you aren't sure whether you would call yourself "
            "a 'gamer'."
        )

    else:
        story(
            "You decide the conversation isn't for you. "
            "There are plenty of other things to talk about."
        )

    research_links(
        "Research and reporting about women in gaming discuss "
        "how harassment, stereotypes, and assumptions about "
        "players can affect whether women feel comfortable "
        "identifying themselves as gamers.",
        [
            (
                "Women in Gaming: A Difficult Intersection",
                "https://www.psychologytoday.com/us/blog/video-game-health/202201/women-in-gaming-a-difficult-intersection"
            )
        ]
    )

    # ---------------- BROTHER AND STARDEW VALLEY ----------------

    line()
    print("A GAME YOU DIDN'T EXPECT")
    line()

    story(
        "One afternoon, you notice your brother playing "
        "something different. Instead of fighting monsters "
        "or competing against other players, he's tending "
        "a farm."
    )

    story(
        "It's Stardew Valley. He tells you he's been playing "
        "for weeks. He has a farm of his own complete with "
        "a fixed green house, working chicken coop, and basement "
        "distelary and has become "
        "surprisingly attached to the villagers."
    )

    story(
        "He invites you to start a farm together."
    )

    choice = choose(
        "What do you do?",
        [
            "Start a shared farm with him.",
            "Watch him play and ask about the game.",
            "Tell him it doesn't look like your kind of game."
        ]
    )

    if choice == 1:
        player["brother_relationship"] += 2
        player["passion"] += 1
        story(
            "You start a farm together. Soon you're planning "
            "where to put crops, arguing about decorations, "
            "and laughing at the villagers (Lewis)."
        )

    elif choice == 2:
        player["brother_relationship"] += 1
        story(
            "You watch him play. He explains the different "
            "characters and shows you his favorite parts."
        )

    else:
        story(
            "Your brother shrugs and keeps playing. He seems "
            "to enjoy it regardless."
        )

    story(
        "Later, you discover that your brother doesn't really "
        "talk about Stardew Valley with his friends. He says "
        "he doesn't think they'd be interested."
    )

    response = choose(
        "What do you say?",
        [
            "Ask why he doesn't tell them about it.",
            "Tell him he should play whatever he enjoys.",
            "Don't question it."
        ]
    )

    if response == 1:
        story(
            "He hesitates. 'I don't know. They'd probably make "
            "fun of me for playing a farming game.'"
        )
        story(
            "He admits that he would like to play it with them, "
            "but he doesn't want to deal with the teasing."
        )
        player["brother_relationship"] += 1

    elif response == 2:
        story(
            "He smiles, but says it's easier to just keep "
            "playing with you."
        )
        player["brother_relationship"] += 1

    else:
        story(
            "You return to your shared farm. Neither of you "
            "brings it up again."
        )

    research_links(
        "Gender expectations can limit boys and men, too. "
        "Games associated with femininity can become something "
        "boys feel they need to hide, even when they genuinely "
        "enjoy playing them.",
        [
            (
                "Sanford and Madill research on gender and gaming",
                "https://www.jstor.org/stable/20054157"
            ),
            (
                "The Gender Equality Quests in Video Games",
                "https://www.jstor.org/stable/resrep70569.12"
            )
        ]
    )

    pause()

    if exit_question() == 2:
        middle_school_ending()
        return False

    return True


# ------------------------------------------------------------
# CHAPTER 3: HIGH SCHOOL
# ------------------------------------------------------------

def genre_scene(genre):

    scenes = {
        "FPS / Competitive Shooters":
            "You've watched friends play competitive shooters. "
            "The teamwork, quick reactions, and excitement "
            "make you curious. You want to see whether you "
            "can keep up.",

        "Co-op / Multiplayer":
            "You enjoy the idea of exploring a world with "
            "other people. Maybe you could join a group, "
            "make friends, and work toward a common goal.",

        "Story-Based Games":
            "You love stories and complicated characters. "
            "You've watched playthroughs of games that seem "
            "to have the depth of a movie or novel. You want "
            "to experience one yourself.",

        "Farming / Life Sims":
            "You remember playing Stardew Valley with your "
            "brother. You enjoy the freedom to build a home, "
            "meet characters, and create your own little world.",

        "Sandbox Games":
            "You like the idea of making your own world. "
            "Games like Minecraft let you build, explore, "
            "and experiment without following one particular story.",

        "Indie Games":
            "You've heard about smaller games with unusual "
            "ideas and creative storytelling. You want to "
            "discover something that feels different."
    }

    story(scenes[genre])


def play_genre(genre):

    line()
    print("YOUR NEW INTEREST: " + genre.upper())
    line()

    genre_scene(genre)
    player["genres"].append(genre)

    if genre == "FPS / Competitive Shooters":
        story(
            "You begin playing with other people online. "
            "At first, you're focused on learning the game. "
            "Then someone hears your voice over the microphone."
        )

        response = choose(
            "A player makes a sexist comment. What do you do?",
            [
                "Speak up and tell them to stop.",
                "Mute them and keep playing.",
                "Leave the match.",
                "Stop using voice chat."
            ]
        )

        if response == 1:
            player["confidence"] += 2
            story(
                "You tell the player that their comment isn't "
                "welcome. A couple of people stay silent. "
                "Someone else agrees with you."
            )

        elif response == 2:
            story(
                "You mute the player. You can still enjoy the "
                "game without listening to them."
            )

        elif response == 3:
            player["belonging"] -= 1
            story(
                "You leave the match. You don't owe strangers "
                "your time or patience."
            )

        else:
            story(
                "You turn off your microphone. You can still "
                "play, but you feel less comfortable communicating."
            )

        research_links(
            "Women have reported experiencing verbal and sexual "
            "harassment in online games, particularly when their "
            "gender becomes apparent to other players.",
            [
                (
                    "Women in Gaming: A Difficult Intersection",
                    "https://www.psychologytoday.com/us/blog/video-game-health/202201/women-in-gaming-a-difficult-intersection"
                )
            ]
        )

    elif genre == "Co-op / Multiplayer":
        story(
            "You join a group of players. Most are friendly, "
            "and you enjoy working together. However, you notice "
            "that people sometimes make assumptions about what "
            "role you should play."
        )

        response = choose(
            "How do you respond?",
            [
                "Choose the role you actually want.",
                "Take the role they expect you to play.",
                "Find another group."
            ]
        )

        if response == 1:
            player["confidence"] += 1
            story(
                "You choose the role you want. It's a small "
                "decision, but it feels good to make it yourself."
            )
        elif response == 2:
            story(
                "You take the role. You don't mind it, but "
                "you wonder whether anyone would have questioned "
                "you if you had chosen differently."
            )
        else:
            player["belonging"] -= 1
            story(
                "You leave the group and look for people "
                "who make you feel more comfortable."
            )

        research_links(
            "Gender stereotypes can influence how players "
            "are expected to behave and which roles they are "
            "encouraged to take in multiplayer games.",
            [
                (
                    "The Gender Equality Quests in Video Games",
                    "https://www.jstor.org/stable/resrep70569.12"
                )
            ]
        )

    elif genre == "Story-Based Games":
        player["passion"] += 2
        story(
            "You become invested in the characters and their "
            "decisions. You love discussing the story with "
            "other people, even if you don't always agree "
            "about what happened."
        )

        response = choose(
            "Someone says story games aren't really games. What do you do?",
            [
                "Explain why you love them.",
                "Ignore the comment.",
                "Wonder whether they might be right."
            ]
        )

        if response == 1:
            player["confidence"] += 1
            story(
                "You explain that games can tell stories in "
                "ways other media cannot. You don't need "
                "anyone else's permission to enjoy them."
            )
        elif response == 2:
            story(
                "You decide not to waste your time arguing."
            )
        else:
            player["confidence"] -= 1
            story(
                "The comment sticks with you longer than "
                "you expected."
            )

        research_links(
            "The idea that some genres are more legitimate "
            "than others can contribute to gatekeeping and "
            "the belief that someone is not a 'real gamer.'",
            [
                (
                    "Women in Gaming: A Difficult Intersection",
                    "https://www.psychologytoday.com/us/blog/video-game-health/202201/women-in-gaming-a-difficult-intersection"
                )
            ]
        )

    elif genre == "Farming / Life Sims":
        player["passion"] += 2
        story(
            "You spend hours decorating, building relationships, "
            "and creating your own world. You love how relaxing "
            "it feels."
        )

        response = choose(
            "Someone asks what games you play.",
            [
                "Tell them proudly about your favorite life sim.",
                "Mention a different game instead.",
                "Say you don't really play video games."
            ]
        )

        if response == 1:
            player["confidence"] += 2
            story(
                "You talk about your farm and everything "
                "you've built. You don't feel the need to "
                "justify why you enjoy it."
            )
        elif response == 2:
            player["confidence"] -= 1
            story(
                "You mention another game, leaving out the "
                "one you actually spend the most time playing."
            )
        else:
            player["belonging"] -= 1
            story(
                "You decide that explaining your interests "
                "isn't worth the effort."
            )

        research_links(
            "Games associated with femininity are sometimes "
            "dismissed as less legitimate than competitive "
            "or action-focused games. This can affect how "
            "players identify themselves.",
            [
                (
                    "The Gender Equality Quests in Video Games",
                    "https://www.jstor.org/stable/resrep70569.12"
                )
            ]
        )

    elif genre == "Sandbox Games":
        player["passion"] += 2
        story(
            "You spend hours building, exploring, and "
            "experimenting. You enjoy having control over "
            "what happens in your world."
        )

        response = choose(
            "A friend asks why you spend so much time building.",
            [
                "Show them what you've made.",
                "Invite them to build something with you.",
                "Keep your creations private."
            ]
        )

        if response == 1:
            player["confidence"] += 1
            story(
                "They seem impressed. You hadn't realized "
                "how much work you'd put into it."
            )
        elif response == 2:
            player["belonging"] += 1
            story(
                "You build together. It becomes something "
                "you both look forward to."
            )
        else:
            story(
                "You keep building on your own. Sometimes "
                "that's exactly what you want."
            )

        research_links(
            "Character customization and creative freedom "
            "can help players express themselves, but games "
            "can also reinforce assumptions about gender.",
            [
                (
                    "The Gender Equality Quests in Video Games",
                    "https://www.jstor.org/stable/resrep70569.12"
                )
            ]
        )

    else:
        player["passion"] += 2
        story(
            "You discover games with unusual mechanics, "
            "beautiful art, and stories that you never would "
            "have expected from a video game."
        )

        response = choose(
            "Someone asks why you like such unusual games.",
            [
                "Tell them you enjoy discovering new things.",
                "Recommend a game to them.",
                "Keep your discoveries to yourself."
            ]
        )

        if response == 1:
            player["confidence"] += 1
            story(
                "You explain that you like games that take risks."
            )
        elif response == 2:
            player["belonging"] += 1
            story(
                "They decide to try your recommendation. "
                "You now have someone to discuss it with."
            )
        else:
            story(
                "You keep exploring on your own."
            )

        research_links(
            "Independent games can create opportunities for "
            "different kinds of stories, characters, and "
            "creative approaches to game design.",
            [
                (
                    "Why I'm Launching a Feminist Video Games Website",
                    "https://www.theguardian.com/games/2026/jan/26/why-im-launching-a-feminist-video-games-website-in-2026-mothership"
                )
            ]
        )


def high_school():

    line()
    print("CHAPTER 3: REDISCOVERING GAMING")
    line()

    story(
        "High school. Your schedule is busier, your friendships "
        "are changing, and you spend more time online."
    )

    story(
        "You still enjoy watching playthroughs. Sometimes "
        "you remember playing games with your brother when "
        "you were younger. You begin to wonder what it would "
        "be like to get back into playing games yourself."
    )

    story(
        "You have heard about several different kinds of games. "
        "Some are competitive, some focus on stories, and "
        "others let you build your own world."
    )

    genres = [
        "FPS / Competitive Shooters",
        "Co-op / Multiplayer",
        "Story-Based Games",
        "Farming / Life Sims",
        "Sandbox Games",
        "Indie Games"
    ]

    choice = choose(
        "Which kind of game would you like to try first?",
        [
            "FPS / Competitive Shooters",
            "Co-op / Multiplayer",
            "Story-Based Games",
            "Farming / Life Sims",
            "Sandbox Games",
            "Indie Games"
        ]
    )

    selected = genres[choice - 1]
    player["first_genre"] = selected
    play_genre(selected)

    # Opportunity to discover another genre

    while True:
        choice = choose(
            "Would you like to explore another kind of game?",
            [
                "Try another genre.",
                "I'm happy with what I'm playing.",
                "I'm ready to move on."
            ]
        )

        if choice == 1:
            remaining = [g for g in genres if g not in player["genres"]]

            if not remaining:
                story("You've explored all six genres!")
                break

            second_choice = choose(
                "What would you like to try?",
                remaining
            )

            play_genre(remaining[second_choice - 1])

        elif choice == 2:
            story(
                "You continue playing the games you enjoy. "
                "You don't feel the need to try everything."
            )
            break

        else:
            break

    pause()

    if exit_question() == 2:
        high_school_ending()
        return False

    return True


# ------------------------------------------------------------
# CHAPTER 4: COLLEGE
# ------------------------------------------------------------

def college():

    line()
    print("CHAPTER 4: IS THIS REALLY FOR ME?")
    line()

    story(
        "You're in college now. You haven't decided exactly "
        "what you want to do with your life. You take classes "
        "in different subjects, trying to figure out what "
        "interests you."
    )

    story(
        "One semester, you decide to take a class about "
        "video games. You're curious about how games are "
        "made, and you think it might be interesting."
    )

    story(
        "During one lecture, the class begins discussing "
        "the experiences of women in the gaming industry."
    )

    story(
        "You hear about GamerGate, harassment directed toward "
        "women in games journalism and development, and "
        "the challenges women have faced in the industry."
    )

    story(
        "The professor also discusses allegations of a "
        "sexist workplace culture at major game companies. "
        "You hadn't realized how serious some of these "
        "issues could be."
    )

    research_links(
        "These sources explore harassment, public criticism "
        "of women in gaming, and allegations of sexism "
        "within the video game industry.",
        [
            (
                "Anita Sarkeesian - TEDxWomen",
                "https://www.youtube.com/watch?v=GZAxwsg9J9Q"
            ),
            (
                "Activision Blizzard Sued over 'Frat Boy Culture' Allegations",
                "https://www.theguardian.com/us-news/2021/jul/22/activision-blizzard-sued-frat-boy-culture-allegations"
            )
        ]
    )

    story(
        "You leave class with a lot to think about. "
        "You have always enjoyed games, but now you're "
        "wondering whether you could ever see yourself "
        "working in the industry."
    )

    response = choose(
        "How do you react?",
        [
            "You're angry. Why should anyone have to deal with this?",
            "You're discouraged. Maybe this industry isn't for you.",
            "You're conflicted. You love games, but the industry worries you.",
            "You're curious. You want to learn more and understand the problems."
        ]
    )

    if response == 1:
        player["confidence"] += 2
        player["development_interest"] += 1
        player["college_reaction"] = "angry"

        story(
            "You feel frustrated. You don't think people should "
            "have to prove that they belong in an industry "
            "because of their gender."
        )

    elif response == 2:
        player["confidence"] -= 1
        player["development_interest"] -= 1
        player["college_reaction"] = "discouraged"

        story(
            "You begin questioning whether pursuing games "
            "would be worth the trouble. You wonder whether "
            "there are other paths that would make you happier."
        )

    elif response == 3:
        player["college_reaction"] = "conflicted"

        story(
            "You still love games, but you're unsure about "
            "the culture surrounding them. You don't know "
            "whether you want to be part of the industry."
        )

    else:
        player["confidence"] += 1
        player["development_interest"] += 2
        player["college_reaction"] = "curious"

        story(
            "You decide that understanding the problem is "
            "important. If people are working to make the "
            "industry better, perhaps you could contribute "
            "to that effort someday."
        )

    research_links(
        "Women continue to work toward creating more welcoming "
        "spaces in gaming journalism, development, and culture.",
        [
            (
                "Why I'm Launching a Feminist Video Games Website",
                "https://www.theguardian.com/games/2026/jan/26/why-im-launching-a-feminist-video-games-website-in-2026-mothership"
            )
        ]
    )

    # ---------------- CAREER CHOICE ----------------

    story(
        "After class, you think about what you want to do "
        "after graduation. You don't need to decide your "
        "entire future today, but you begin considering "
        "your options."
    )

    choice = choose(
        "What interests you most?",
        [
            "Explore game development as a possible career.",
            "Continue enjoying games, but keep them as a hobby.",
            "Focus on a different career entirely."
        ]
    )

    if choice == 1:
        player["development_interest"] += 2
        player["confidence"] += 1
        story(
            "You decide to look into game design courses, "
            "development opportunities, and possible careers."
        )

    elif choice == 2:
        player["passion"] += 1
        story(
            "You decide that you don't need to work in the "
            "industry to enjoy games."
        )

    else:
        player["development_interest"] -= 1
        story(
            "You begin focusing on a different career path. "
            "You can still enjoy games without making them "
            "part of your professional life."
        )

    pause()

    if exit_question() == 2:
        college_ending()
        return False

    return True


# ------------------------------------------------------------
# CHAPTER 5: ADULTHOOD
# ------------------------------------------------------------

def adulthood():

    line()
    print("CHAPTER 5: WHAT COMES NEXT?")
    line()

    story(
        "Years have passed. You're an adult now. You have "
        "your own responsibilities, relationships, and "
        "priorities."
    )

    story(
        "You think back to the games you played as a child, "
        "the friends you made, the uncomfortable moments, "
        "and the things you discovered along the way."
    )

    story(
        "You also think about how much the gaming industry "
        "has changed, and how much work there is still to do."
    )

    research_links(
        "Women are continuing to create new opportunities "
        "in the games industry and challenge the assumption "
        "that gaming is primarily for men.",
        [
            (
                "Why I'm Launching a Feminist Video Games Website",
                "https://www.theguardian.com/games/2026/jan/26/why-im-launching-a-feminist-video-games-website-in-2026-mothership"
            )
        ]
    )

    story(
        "You find yourself thinking about what video games "
        "mean to you now."
    )

    choice = choose(
        "What role do video games play in your life?",
        [
            "I want to create games of my own.",
            "I want to keep playing and find a community.",
            "I enjoy games, but I don't identify as a gamer.",
            "I rarely play anymore, and that's okay."
        ]
    )

    # ---------------- ENDING 1: DEVELOPER ----------------

    if choice == 1:

        if player["development_interest"] >= 1:
            ending(
                "The Developer",
                "You pursue game development. It isn't always "
                "easy, and you encounter challenges along the "
                "way, but you find people who share your passion. "
                "Eventually, you begin working on games of your "
                "own. You want to create worlds and characters "
                "that make young players excited to pick up "
                "a controller, no matter who they are.",
                "Your experiences helped shape what you want "
                "the industry to become. You cannot change "
                "everything, but you can contribute to making "
                "games more welcoming."
            )
        else:
            ending(
                "A New Beginning",
                "You decide to explore game development. "
                "It is a new direction, and you don't know "
                "exactly where it will take you. But you're "
                "excited to learn and create something of "
                "your own.",
                "You don't have to have known your entire "
                "life that you wanted to make games. "
                "Sometimes a new interest begins with curiosity."
            )

    # ---------------- ENDING 2: COMMUNITY ----------------

    elif choice == 2:

        if player["belonging"] >= 1 or player["confidence"] >= 2:
            ending(
                "The Community",
                "You find a group of people who share your "
                "interests and welcome you without asking "
                "you to prove anything. You play different "
                "kinds of games together, share recommendations, "
                "and enjoy each other's company. For the first "
                "time in a long while, you feel completely "
                "comfortable being yourself.",
                "Gaming communities are not automatically "
                "welcoming or hostile. The people in them "
                "help determine what kind of space they become."
            )
        else:
            ending(
                "Finding Your People",
                "It takes time, but you eventually discover "
                "a group of players who make gaming enjoyable "
                "again. You don't need to be the best player "
                "or know every game. You just need people "
                "who enjoy playing with you.",
                "Belonging is not something you should have "
                "to earn by meeting someone else's expectations."
            )

    # ---------------- ENDING 3: CASUAL PLAYER ----------------

    elif choice == 3:
        ending(
            "The Casual Player",
            "You continue playing games occasionally. Sometimes "
            "you play a story-driven game, sometimes you return "
            "to an old favorite, and sometimes you watch "
            "someone else play. You don't particularly care "
            "whether people consider you a gamer.",
            "You don't need a label to enjoy something. "
            "Gaming can be part of your life without becoming "
            "your identity."
        )

    # ---------------- ENDING 4: LEAVING GAMING ----------------

    else:
        ending(
            "That's the End",
            "You rarely play video games anymore. Your life "
            "is full of other interests and experiences. "
            "Every once in a while, you remember playing "
            "with your brother or watching your father play "
            "Skyrim. Maybe you turn on Wordle in the morning, "
            "or maybe you don't play anything at all. "
            "Either way, you're happy.",
            "There is no failure in leaving gaming behind. "
            "The problem this story explores is not that "
            "some people stop playing games. It is that "
            "gender expectations and exclusion can prevent "
            "people from enjoying something they might "
            "otherwise love."
        )


# ------------------------------------------------------------
# MAIN GAME
# ------------------------------------------------------------

def main():

    introduction()

    if not childhood():
        return

    if not middle_school():
        return

    if not high_school():
        return

    if not college():
        return

    adulthood()


# Start the game
if __name__ == "__main__":
    main()

