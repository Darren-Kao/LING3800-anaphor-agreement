from random import sample, seed
import argparse

# Random seed
seed(42)

# Constants

# 77 nouns
OCCS_SG = ["professor","student","president","judge","senator","secretary","doctor","lawyer","scientist","banker","tourist", "artist","author","actor","athlete", "teacher", "engineer", "accountant", "architect", "chef", "photographer", "farmer", "ambassador", "astronaut", "astronomer", "blacksmith", "baker", "barber", "biologist", "butler", "chemist", "composer", "cartoonist", "coach", "captain", "carpenter", "dancer", "director", "drummer", "detective", "explorer", "economist", "editor", "governor", "gardener", "illustrator", "intern", "inventor", "journalist", "linguist", "manager", "magician", "mayor", "miner", "mathematician", "musician", "novelist", "nurse", "painter", "philosopher", "physicist", "politician", "programmer", "pilot", "poet", "reporter", "referee", "sailor", "spy", "translator", "treasurer", "technician", "tutor", "umpire", "violinist", "writer", "librarian"]
OCCS_PL = ["professors","students","presidents","judges","senators","secretaries","doctors","lawyers","scientists","bankers","tourists", "artists","authors","actors","athletes", "teachers", "engineers", "accountants", "architects", "chefs", "photographers", "farmers", "ambassadors", "astronauts", "astronomers", "blacksmiths", "bakers", "barbers", "biologists", "butlers", "chemists", "composers", "cartoonists", "coaches", "captains", "carpenters", "dancers", "directors", "drummers", "detectives", "explorers", "economists", "editors", "governors", "gardeners", "illustrators", "interns", "inventors", "journalists", "linguists", "managers", "magicians", "mayors", "miners", "mathematicians", "musicians", "novelists", "nurses", "painters", "philosophers", "physicists", "politicians", "programmers", "pilots", "poets", "reporters", "referees", "sailors", "spies", "translators", "treasurers", "technicians", "tutors", "umpires", "violinists", "writers", "librarians"]

# # 77 uncountable nouns (foods)
# FOODS = ["ale", "alfalfa", "arugula", "barley", "basil", "beef", "beer", "bread", "broccoli", "butter", "cake", "celery", "cereal", "champagne", "cheese", "chocolate", "cider", "coffee", "corn", "cream", "curry", "dill", "espresso", "fennel", "garlic", "gin", "ginger", "gravy", "ham", "honey", "hummus", "ice", "jam", "juice", "kale", "ketchup", "lettuce", "mayonnaise", "mead", "milk", "mustard", "mutton", "nutmeg", "oregano", "paprika", "parsley", "pasta", "pesto", "pie", "pizza", "pork", "quinoa", "rhubarb", "rice", "rosemary", "rum", "saffron", "salad", "salt", "soda", "soup", "spinach", "sugar", "tarragon", "tequila", "udon", "vanilla", "veal", "venison", "vinegar", "vodka", "tea", "water", "wasabi", "whiskey", "wine", "yogurt"]

# # 1 verb
# VERBS = ["see"]

# # 50 adjectives for occupations
# OCC_ADJS = ["affectionate", "amicable", "brave", "benevolent", "competent", "calm", "diligent", "devoted", "enthusiastic", "elated", "fearless", "friendly", "gracious", "gentle", "happy", "hardworking", "industrious", "imaginative", "joyful", "jittery", "kind", "knowledgable", "loyal", "likeable", "magnanimous", "modest", "noble", "nonchalant", "observant", "obedient", "patient", "peaceful", "quiet", "qualified", "reliable", "resourceful", "sincere", "smart", "trustworthy", "talkative", "understanding", "unbothered", "vivacious", "vocal", "wealthy", "wise", "exalted", "excited", "youthful", "zealous"]

# # 50 adjectives for foods
# FOOD_ADJS = ["airy", "appetizing", "aromatic", "bitter", "bland", "buttery", "creamy", "crisp", "crunchy", "decadent", "delicate", "delicious", "dense", "disgusting", "dry", "fishy", "fluffy", "fragrant", "fresh", "fruity", "greasy", "juicy", "mild", "light", "luscious", "nutty", "oily", "piquant", "pungent", "rich", "refreshing", "salty", "savory", "scrumptious", "sharp", "smoky", "soft", "sour", "spicy", "spongy", "stale", "sweet", "tangy", "tasty", "tender", "umami", "unseasoned", "wet", "yummy", "zesty"]

def parse_args():
    parser = argparse.ArgumentParser()
    parser.add_argument("--prefix", help="prefix of file to save the sequences to", type=str, default="dataset/")
    return parser.parse_args()

def generate_pairs(occs_sg, occs_pl):
    sentences = []

    sample_indices = sample(range(77 ** 2), k = 250)
    sample_indices.sort()

    count = 0

    for i in range(len(occs_sg)):
        sg = occs_sg[i]
        sg2 = occs_sg[(i + 1) % len(occs_sg)]
        for j in range(len(occs_pl)):

            if len(sample_indices) == 0 or count != sample_indices[0]:
                count += 1
                continue

            sample_indices.pop(0)

            pl = occs_pl[j]
            pl2 = occs_pl[(j + 1) % len(occs_pl)]
            # The SG/PL near the PL/SG loved ___
            sentence = ("first_object\t" + "near\t" + 
                " ".join(["The", sg, "near", "the", pl, "loved", "himself"]) + "\t" + 
                " ".join(["The", pl, "near", "the", sg, "loved", "himself"]))
            sentences.append(sentence)
            sentence = ("first_object\t" + "near\t" + 
                " ".join(["The", pl, "near", "the", sg, "loved", "themselves"]) + "\t" + 
                " ".join(["The", sg, "near", "the", pl, "loved", "themselves"]))
            sentences.append(sentence)

            # The SG/PL of the PL/SG loved ___
            sentence = ("first_object\t" + "of\t" + 
                " ".join(["The", sg, "of", "the", pl, "loved", "himself"]) + "\t" + 
                " ".join(["The", pl, "of", "the", sg, "loved", "himself"]))
            sentences.append(sentence)
            sentence = ("first_object\t" + "of\t" + 
                " ".join(["The", pl, "of", "the", sg, "loved", "themselves"]) + "\t" + 
                " ".join(["The", sg, "of", "the", pl, "loved", "themselves"]))
            sentences.append(sentence)

            # The SG/PL’s newest PL/SG loved ___
            sentence = ("last_object\t" + "\'s\t" + 
                " ".join(["The", sg + "\'s", "newest", pl, "loved", "themselves"]) + "\t" + 
                " ".join(["The", pl + "\'s", "newest", sg, "loved", "themselves"]))
            sentences.append(sentence)
            sentence = ("last_object\t" + "\'s\t" + 
                " ".join(["The", pl + "\'s", "newest", sg, "loved", "himself"]) + "\t" + 
                " ".join(["The", sg + "\'s", "newest", pl, "loved", "himself"]))
            sentences.append(sentence)

            # Because of the SG/PL the PL/SG loved ___
            sentence = ("last_object\t" + "because\t" + 
                " ".join(["Because", "of", "the", sg, "the", pl, "loved", "themselves"]) + "\t" + 
                " ".join(["Because", "of", "the", pl, "the", sg, "loved", "themselves"]))
            sentences.append(sentence)
            sentence = ("last_object\t" + "because\t" + 
                " ".join(["Because", "of", "the", pl, "the", sg, "loved", "himself"]) + "\t" + 
                " ".join(["Because", "of", "the", sg, "the", pl, "loved", "himself"]))
            sentences.append(sentence)

            # The SG/PL hired the PL/SG for ___
            sentence = ("first_prep\t" + "hired\t" + 
                " ".join(["The", sg, "hired", "the", pl, "for", "himself"]) + "\t" + 
                " ".join(["The", pl, "hired", "the", sg, "for", "himself"]))
            sentences.append(sentence)
            sentence = ("first_prep\t" + "hired\t" + 
                " ".join(["The", pl, "hired", "the", sg, "for", "themselves"]) + "\t" + 
                " ".join(["The", sg, "hired", "the", pl, "for", "themselves"]))
            sentences.append(sentence)

            # The SG/PL wrote the PL/SG about ___
            sentence = ("first_prep\t" + "wrote\t" + 
                " ".join(["The", sg, "wrote", "the", pl, "about", "himself"]) + "\t" + 
                " ".join(["The", pl, "wrote", "the", sg, "about", "himself"]))
            sentences.append(sentence)
            sentence = ("first_prep\t" + "wrote\t" + 
                " ".join(["The", pl, "wrote", "the", sg, "about", "themselves"]) + "\t" + 
                " ".join(["The", sg, "wrote", "the", pl, "about", "themselves"]))
            sentences.append(sentence)

            # Near the SG/PL the PL/SG takled about ___
            sentence = ("last_prep\t" + "talked\t" + 
                " ".join(["Near", "the", sg, "the", pl, "talked", "about", "themselves"]) + "\t" + 
                " ".join(["Near", "the", pl, "the", sg, "talked", "about", "themselves"]))
            sentences.append(sentence)
            sentence = ("last_prep\t" + "talked\t" + 
                " ".join(["Near", "the", pl, "the", sg, "talked", "about", "himself"]) + "\t" + 
                " ".join(["Near", "the", sg, "the", pl, "talked", "about", "himself"]))
            sentences.append(sentence)

            # Instead of the SG/PL the PL/SG pointed at themselves
            sentence = ("last_prep\t" + "pointed\t" + 
                " ".join(["Instead", "of", "the", sg, "the", pl, "pointed", "at", "themselves"]) + "\t" + 
                " ".join(["Instead", "of", "the", pl, "the", sg, "pointed", "at", "themselves"]))
            sentences.append(sentence)
            sentence = ("last_prep\t" + "pointed\t" + 
                " ".join(["Instead", "of", "the", pl, "the", sg, "pointed", "at", "himself"]) + "\t" + 
                " ".join(["Instead", "of", "the", sg, "the", pl, "pointed", "at", "himself"]))
            sentences.append(sentence)

            # The SG/PL’s newest PL/SG near the SG2/PL2 loved ___
            sentence = ("neither_object\t" + "\'s\t" + 
                " ".join(["The", sg + "\'s", "newest", pl, "near", "the", sg2, "loved", "themselves"]) + "\t" + 
                " ".join(["The", pl + "\'s", "newest", sg, "near", "the", pl2, "loved", "themselves"]))
            sentences.append(sentence)
            sentence = ("neither_object\t" + "\'s\t" + 
                " ".join(["The", pl + "\'s", "newest", sg, "near", "the", pl2, "loved", "himself"]) + "\t" + 
                " ".join(["The", sg + "\'s", "newest", pl, "near", "the", sg2, "loved", "himself"]))
            sentences.append(sentence)

            # Because of the SG/PL the PL/SG of the SG2/PL2 loved ___
            sentence = ("neither_object\t" + "because\t" + 
                " ".join(["Because", "of", "the", sg, "the", pl, "of", "the", sg2, "loved", "themselves"]) + "\t" + 
                " ".join(["Because", "of", "the", pl, "the", sg, "of", "the", pl2, "loved", "themselves"]))
            sentences.append(sentence)
            sentence = ("neither_object\t" + "because\t" + 
                " ".join(["Because", "of", "the", pl, "the", sg, "of", "the", pl2, "loved", "himself"]) + "\t" + 
                " ".join(["Because", "of", "the", sg, "the", pl, "of", "the", sg2, "loved", "himself"]))
            sentences.append(sentence)

            # Instead of the PL/SG the SG/PL hired the PL2/SG2 for ___
            sentence = ("neither_prep\t" + "hired\t" + 
                " ".join(["Instead", "of", "the", pl, "the", sg, "hired", "the", pl2, "for", "himself"]) + "\t" + 
                " ".join(["Instead", "of", "the", sg, "the", pl, "hired", "the", sg2, "for", "himself"]))
            sentences.append(sentence)
            sentence = ("neither_prep\t" + "hired\t" + 
                " ".join(["Instead", "of", "the", sg, "the", pl, "hired", "the", sg2, "for", "themselves"]) + "\t" + 
                " ".join(["Instead", "of", "the", pl, "the", sg, "hired", "the", pl2, "for", "themselves"]))
            sentences.append(sentence)

            # Near the PL/SG the SG/PL wrote the PL2/SG2 about ___
            sentence = ("neither_prep\t" + "wrote\t" + 
                " ".join(["Near", "the", pl, "the", sg, "wrote", "the", pl2, "about", "himself"]) + "\t" + 
                " ".join(["Near", "the", sg, "the", pl, "wrote", "the", sg2, "about", "himself"]))
            sentences.append(sentence)
            sentence = ("neither_prep\t" + "wrote\t" + 
                " ".join(["Near", "the", sg, "the", pl, "wrote", "the", sg2, "about", "themselves"]) + "\t" + 
                " ".join(["Near", "the", pl, "the", sg, "wrote", "the", pl2, "about", "themselves"]))
            sentences.append(sentence)

            count += 1

    return sentences

def save_pairs(prefix, pairs):
    with open(prefix + "pairs.txt", "w") as fo_train:
        fo_train.write("category\tsentence_format\tgrammatical_sentence\tungrammatical_sentence\n")
        for pair in pairs:
            fo_train.write(pair + "\n")

def save_word_lists(prefix, occs_sg, occs_pl):
    with open(prefix + "occs_sg.txt", "w") as fo:
        for noun in occs_sg:
            fo.write(noun + "\n")
    with open(prefix + "occs_pl.txt", "w") as fo:
        for noun in occs_pl:
            fo.write(noun + "\n")  

def main():
    args = parse_args()
    
    # Generate all possible sentences
    pairs = generate_pairs(OCCS_SG, OCCS_PL)
    
    # Save sentences to files
    save_pairs(args.prefix, pairs)
    
    # Save word lists
    save_word_lists(args.prefix, OCCS_SG, OCCS_PL)

if __name__ == "__main__":
    main()