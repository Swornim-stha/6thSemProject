import sys
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from app import create_app
from extensions import db
from models.book import Book
import random

app = create_app()

# Real books with actual Open Library cover ISBNs
REAL_BOOKS = [
    # Fiction
    {"title": "1984",                          "author": "George Orwell",             "genre": "Fiction",         "isbn": "9780451524935", "year": 1949, "pages": 328,  "rating": 4.7},
    {"title": "To Kill a Mockingbird",         "author": "Harper Lee",                "genre": "Fiction",         "isbn": "9780061935466", "year": 1960, "pages": 281,  "rating": 4.8},
    {"title": "The Great Gatsby",              "author": "F. Scott Fitzgerald",       "genre": "Fiction",         "isbn": "9780743273565", "year": 1925, "pages": 180,  "rating": 4.2},
    {"title": "One Hundred Years of Solitude", "author": "Gabriel García Márquez",    "genre": "Fiction",         "isbn": "9780060883287", "year": 1967, "pages": 417,  "rating": 4.6},
    {"title": "Brave New World",               "author": "Aldous Huxley",             "genre": "Fiction",         "isbn": "9780060850524", "year": 1932, "pages": 311,  "rating": 4.5},
    {"title": "The Catcher in the Rye",        "author": "J.D. Salinger",             "genre": "Fiction",         "isbn": "9780316769174", "year": 1951, "pages": 277,  "rating": 4.0},
    {"title": "Lord of the Flies",             "author": "William Golding",           "genre": "Fiction",         "isbn": "9780571191475", "year": 1954, "pages": 224,  "rating": 4.1},
    {"title": "The Alchemist",                 "author": "Paulo Coelho",              "genre": "Fiction",         "isbn": "9780062315007", "year": 1988, "pages": 197,  "rating": 4.3},
    {"title": "Anna Karenina",                 "author": "Leo Tolstoy",               "genre": "Fiction",         "isbn": "9780143035008", "year": 1878, "pages": 864,  "rating": 4.6},
    {"title": "The Picture of Dorian Gray",    "author": "Oscar Wilde",               "genre": "Fiction",         "isbn": "9780141439570", "year": 1890, "pages": 254,  "rating": 4.4},
    {"title": "Wuthering Heights",             "author": "Emily Brontë",              "genre": "Fiction",         "isbn": "9780141439556", "year": 1847, "pages": 342,  "rating": 4.2},
    {"title": "Jane Eyre",                     "author": "Charlotte Brontë",          "genre": "Fiction",         "isbn": "9780141441146", "year": 1847, "pages": 532,  "rating": 4.5},
    {"title": "The Brothers Karamazov",        "author": "Fyodor Dostoevsky",         "genre": "Fiction",         "isbn": "9780374528379", "year": 1880, "pages": 796,  "rating": 4.7},
    {"title": "Crime and Punishment",          "author": "Fyodor Dostoevsky",         "genre": "Fiction",         "isbn": "9780143058144", "year": 1866, "pages": 671,  "rating": 4.5},
    {"title": "Middlemarch",                   "author": "George Eliot",              "genre": "Fiction",         "isbn": "9780141439549", "year": 1871, "pages": 904,  "rating": 4.4},
    {"title": "Beloved",                       "author": "Toni Morrison",             "genre": "Fiction",         "isbn": "9781400033416", "year": 1987, "pages": 321,  "rating": 4.3},
    {"title": "The Sun Also Rises",            "author": "Ernest Hemingway",          "genre": "Fiction",         "isbn": "9780743297332", "year": 1926, "pages": 251,  "rating": 4.1},
    {"title": "Lolita",                        "author": "Vladimir Nabokov",          "genre": "Fiction",         "isbn": "9780679723165", "year": 1955, "pages": 336,  "rating": 4.2},
    {"title": "Catch-22",                      "author": "Joseph Heller",             "genre": "Fiction",         "isbn": "9780684833392", "year": 1961, "pages": 453,  "rating": 4.4},
    {"title": "The Trial",                     "author": "Franz Kafka",               "genre": "Fiction",         "isbn": "9780805209990", "year": 1925, "pages": 255,  "rating": 4.2},

    # Science Fiction
    {"title": "Dune",                          "author": "Frank Herbert",             "genre": "Science Fiction", "isbn": "9780441013593", "year": 1965, "pages": 688,  "rating": 4.8},
    {"title": "Foundation",                    "author": "Isaac Asimov",              "genre": "Science Fiction", "isbn": "9780553293357", "year": 1951, "pages": 255,  "rating": 4.7},
    {"title": "The Hitchhiker's Guide",        "author": "Douglas Adams",             "genre": "Science Fiction", "isbn": "9780345391803", "year": 1979, "pages": 193,  "rating": 4.8},
    {"title": "Neuromancer",                   "author": "William Gibson",            "genre": "Science Fiction", "isbn": "9780441569595", "year": 1984, "pages": 271,  "rating": 4.3},
    {"title": "Ender's Game",                  "author": "Orson Scott Card",          "genre": "Science Fiction", "isbn": "9780812550702", "year": 1985, "pages": 352,  "rating": 4.7},
    {"title": "The Left Hand of Darkness",     "author": "Ursula K. Le Guin",         "genre": "Science Fiction", "isbn": "9780441478125", "year": 1969, "pages": 286,  "rating": 4.4},
    {"title": "Fahrenheit 451",                "author": "Ray Bradbury",              "genre": "Science Fiction", "isbn": "9781451673319", "year": 1953, "pages": 249,  "rating": 4.6},
    {"title": "Slaughterhouse-Five",           "author": "Kurt Vonnegut",             "genre": "Science Fiction", "isbn": "9780385333481", "year": 1969, "pages": 215,  "rating": 4.6},
    {"title": "The War of the Worlds",         "author": "H.G. Wells",                "genre": "Science Fiction", "isbn": "9780486295060", "year": 1898, "pages": 192,  "rating": 4.2},
    {"title": "Do Androids Dream",             "author": "Philip K. Dick",            "genre": "Science Fiction", "isbn": "9780345404473", "year": 1968, "pages": 244,  "rating": 4.5},
    {"title": "Snow Crash",                    "author": "Neal Stephenson",           "genre": "Science Fiction", "isbn": "9780553380958", "year": 1992, "pages": 470,  "rating": 4.4},
    {"title": "Hyperion",                      "author": "Dan Simmons",               "genre": "Science Fiction", "isbn": "9780553283686", "year": 1989, "pages": 482,  "rating": 4.7},
    {"title": "The Martian",                   "author": "Andy Weir",                 "genre": "Science Fiction", "isbn": "9780553418026", "year": 2011, "pages": 369,  "rating": 4.8},
    {"title": "Solaris",                       "author": "Stanislaw Lem",             "genre": "Science Fiction", "isbn": "9780156027601", "year": 1961, "pages": 204,  "rating": 4.3},
    {"title": "The Time Machine",              "author": "H.G. Wells",                "genre": "Science Fiction", "isbn": "9780486284729", "year": 1895, "pages": 118,  "rating": 4.1},
    {"title": "Childhood's End",               "author": "Arthur C. Clarke",          "genre": "Science Fiction", "isbn": "9780345444059", "year": 1953, "pages": 224,  "rating": 4.4},
    {"title": "The Forever War",               "author": "Joe Haldeman",              "genre": "Science Fiction", "isbn": "9780312536633", "year": 1974, "pages": 236,  "rating": 4.4},
    {"title": "Rendezvous with Rama",          "author": "Arthur C. Clarke",          "genre": "Science Fiction", "isbn": "9780553287899", "year": 1973, "pages": 243,  "rating": 4.4},
    {"title": "The Stars My Destination",      "author": "Alfred Bester",             "genre": "Science Fiction", "isbn": "9780679767800", "year": 1956, "pages": 236,  "rating": 4.3},
    {"title": "A Fire Upon the Deep",          "author": "Vernor Vinge",              "genre": "Science Fiction", "isbn": "9780812515282", "year": 1992, "pages": 391,  "rating": 4.4},

    # Mystery
    {"title": "And Then There Were None",      "author": "Agatha Christie",           "genre": "Mystery",         "isbn": "9780312330873", "year": 1939, "pages": 264,  "rating": 4.7},
    {"title": "The Girl with the Dragon Tattoo","author": "Stieg Larsson",            "genre": "Mystery",         "isbn": "9780307949486", "year": 2005, "pages": 672,  "rating": 4.5},
    {"title": "Gone Girl",                     "author": "Gillian Flynn",             "genre": "Mystery",         "isbn": "9780307588364", "year": 2012, "pages": 422,  "rating": 4.2},
    {"title": "The Big Sleep",                 "author": "Raymond Chandler",          "genre": "Mystery",         "isbn": "9780394758282", "year": 1939, "pages": 231,  "rating": 4.3},
    {"title": "In the Woods",                  "author": "Tana French",               "genre": "Mystery",         "isbn": "9780143113492", "year": 2007, "pages": 429,  "rating": 4.3},
    {"title": "Sharp Objects",                 "author": "Gillian Flynn",             "genre": "Mystery",         "isbn": "9780307341556", "year": 2006, "pages": 254,  "rating": 4.1},
    {"title": "The Hound of the Baskervilles", "author": "Arthur Conan Doyle",        "genre": "Mystery",         "isbn": "9780140437867", "year": 1902, "pages": 256,  "rating": 4.5},
    {"title": "Rebecca",                       "author": "Daphne du Maurier",         "genre": "Mystery",         "isbn": "9780380730407", "year": 1938, "pages": 449,  "rating": 4.5},
    {"title": "The Name of the Rose",          "author": "Umberto Eco",               "genre": "Mystery",         "isbn": "9780156001311", "year": 1980, "pages": 502,  "rating": 4.4},
    {"title": "Big Little Lies",               "author": "Liane Moriarty",            "genre": "Mystery",         "isbn": "9780425274866", "year": 2014, "pages": 460,  "rating": 4.4},
    {"title": "The Woman in White",            "author": "Wilkie Collins",            "genre": "Mystery",         "isbn": "9780141439617", "year": 1859, "pages": 672,  "rating": 4.3},
    {"title": "Murder on the Orient Express",  "author": "Agatha Christie",           "genre": "Mystery",         "isbn": "9780062073501", "year": 1934, "pages": 256,  "rating": 4.6},
    {"title": "The Secret History",            "author": "Donna Tartt",               "genre": "Mystery",         "isbn": "9781400031702", "year": 1992, "pages": 559,  "rating": 4.4},
    {"title": "Behind Closed Doors",           "author": "B.A. Paris",                "genre": "Mystery",         "isbn": "9781250121004", "year": 2016, "pages": 368,  "rating": 4.2},
    {"title": "The Silent Patient",            "author": "Alex Michaelides",          "genre": "Mystery",         "isbn": "9781250301697", "year": 2019, "pages": 336,  "rating": 4.5},
    {"title": "The Reversal",                  "author": "Michael Connelly",          "genre": "Mystery",         "isbn": "9780316069359", "year": 2010, "pages": 400,  "rating": 4.3},
    {"title": "Mystic River",                  "author": "Dennis Lehane",             "genre": "Mystery",         "isbn": "9780688163167", "year": 2001, "pages": 401,  "rating": 4.4},
    {"title": "The Poet",                      "author": "Michael Connelly",          "genre": "Mystery",         "isbn": "9780316881661", "year": 1996, "pages": 389,  "rating": 4.4},
    {"title": "Dark Places",                   "author": "Gillian Flynn",             "genre": "Mystery",         "isbn": "9780307341570", "year": 2009, "pages": 349,  "rating": 4.1},
    {"title": "The Girl on the Train",         "author": "Paula Hawkins",             "genre": "Mystery",         "isbn": "9781594634024", "year": 2015, "pages": 323,  "rating": 4.1},

    # Romance
    {"title": "Pride and Prejudice",           "author": "Jane Austen",               "genre": "Romance",         "isbn": "9780141439518", "year": 1813, "pages": 432,  "rating": 4.8},
    {"title": "Outlander",                     "author": "Diana Gabaldon",            "genre": "Romance",         "isbn": "9780440212560", "year": 1991, "pages": 850,  "rating": 4.7},
    {"title": "The Notebook",                  "author": "Nicholas Sparks",           "genre": "Romance",         "isbn": "9780446605236", "year": 1996, "pages": 214,  "rating": 4.2},
    {"title": "Me Before You",                 "author": "Jojo Moyes",                "genre": "Romance",         "isbn": "9780143124542", "year": 2012, "pages": 369,  "rating": 4.5},
    {"title": "It Ends with Us",               "author": "Colleen Hoover",            "genre": "Romance",         "isbn": "9781501110368", "year": 2016, "pages": 385,  "rating": 4.6},
    {"title": "The Hating Game",               "author": "Sally Thorne",              "genre": "Romance",         "isbn": "9780062439598", "year": 2016, "pages": 384,  "rating": 4.4},
    {"title": "Eleanor Oliphant is Fine",      "author": "Gail Honeyman",             "genre": "Romance",         "isbn": "9780735220683", "year": 2017, "pages": 327,  "rating": 4.5},
    {"title": "The Time Traveler's Wife",      "author": "Audrey Niffenegger",        "genre": "Romance",         "isbn": "9780156029438", "year": 2003, "pages": 546,  "rating": 4.4},
    {"title": "Sense and Sensibility",         "author": "Jane Austen",               "genre": "Romance",         "isbn": "9780141439662", "year": 1811, "pages": 374,  "rating": 4.5},
    {"title": "Beach Read",                    "author": "Emily Henry",               "genre": "Romance",         "isbn": "9781984806734", "year": 2020, "pages": 368,  "rating": 4.3},
    {"title": "People We Meet on Vacation",    "author": "Emily Henry",               "genre": "Romance",         "isbn": "9781984806758", "year": 2021, "pages": 369,  "rating": 4.5},
    {"title": "The Kiss Quotient",             "author": "Helen Hoang",               "genre": "Romance",         "isbn": "9780451490803", "year": 2018, "pages": 336,  "rating": 4.3},
    {"title": "Verity",                        "author": "Colleen Hoover",            "genre": "Romance",         "isbn": "9781538724736", "year": 2018, "pages": 336,  "rating": 4.6},
    {"title": "November 9",                    "author": "Colleen Hoover",            "genre": "Romance",         "isbn": "9781501110320", "year": 2015, "pages": 310,  "rating": 4.5},
    {"title": "Attachments",                   "author": "Rainbow Rowell",            "genre": "Romance",         "isbn": "9780452297548", "year": 2011, "pages": 323,  "rating": 4.3},
    {"title": "The Lucky One",                 "author": "Nicholas Sparks",           "genre": "Romance",         "isbn": "9780446618526", "year": 2008, "pages": 368,  "rating": 4.2},
    {"title": "One Day in December",           "author": "Josie Silver",              "genre": "Romance",         "isbn": "9780525622529", "year": 2018, "pages": 389,  "rating": 4.3},
    {"title": "The Proposal",                  "author": "Jasmine Guillory",          "genre": "Romance",         "isbn": "9780399587665", "year": 2018, "pages": 307,  "rating": 4.0},
    {"title": "Ugly Love",                     "author": "Colleen Hoover",            "genre": "Romance",         "isbn": "9781476753195", "year": 2014, "pages": 328,  "rating": 4.4},
    {"title": "The Duke and I",                "author": "Julia Quinn",               "genre": "Romance",         "isbn": "9780062353689", "year": 2000, "pages": 384,  "rating": 4.4},

    # Fantasy
    {"title": "The Lord of the Rings",         "author": "J.R.R. Tolkien",            "genre": "Fantasy",         "isbn": "9780618640157", "year": 1954, "pages": 1178, "rating": 4.9},
    {"title": "Harry Potter and the Sorcerer's Stone","author": "J.K. Rowling",       "genre": "Fantasy",         "isbn": "9780439708180", "year": 1997, "pages": 309,  "rating": 4.9},
    {"title": "A Game of Thrones",             "author": "George R.R. Martin",        "genre": "Fantasy",         "isbn": "9780553573404", "year": 1996, "pages": 694,  "rating": 4.8},
    {"title": "The Name of the Wind",          "author": "Patrick Rothfuss",          "genre": "Fantasy",         "isbn": "9780756404741", "year": 2007, "pages": 662,  "rating": 4.7},
    {"title": "The Way of Kings",              "author": "Brandon Sanderson",         "genre": "Fantasy",         "isbn": "9780765326355", "year": 2010, "pages": 1007, "rating": 4.8},
    {"title": "American Gods",                 "author": "Neil Gaiman",               "genre": "Fantasy",         "isbn": "9780380789030", "year": 2001, "pages": 465,  "rating": 4.5},
    {"title": "Good Omens",                    "author": "Terry Pratchett",           "genre": "Fantasy",         "isbn": "9780060853976", "year": 1990, "pages": 432,  "rating": 4.7},
    {"title": "The Hobbit",                    "author": "J.R.R. Tolkien",            "genre": "Fantasy",         "isbn": "9780547928227", "year": 1937, "pages": 366,  "rating": 4.8},
    {"title": "Mistborn",                      "author": "Brandon Sanderson",         "genre": "Fantasy",         "isbn": "9780765311788", "year": 2006, "pages": 541,  "rating": 4.7},
    {"title": "The Lies of Locke Lamora",      "author": "Scott Lynch",               "genre": "Fantasy",         "isbn": "9780553588941", "year": 2006, "pages": 499,  "rating": 4.6},
    {"title": "Assassin's Apprentice",         "author": "Robin Hobb",                "genre": "Fantasy",         "isbn": "9780553573398", "year": 1995, "pages": 356,  "rating": 4.5},
    {"title": "The Blade Itself",              "author": "Joe Abercrombie",           "genre": "Fantasy",         "isbn": "9781591025948", "year": 2006, "pages": 515,  "rating": 4.5},
    {"title": "Circe",                         "author": "Madeline Miller",           "genre": "Fantasy",         "isbn": "9780316556347", "year": 2018, "pages": 393,  "rating": 4.7},
    {"title": "The Night Circus",              "author": "Erin Morgenstern",          "genre": "Fantasy",         "isbn": "9780307744432", "year": 2011, "pages": 387,  "rating": 4.5},
    {"title": "Jonathan Strange",             "author": "Susanna Clarke",             "genre": "Fantasy",         "isbn": "9781582344249", "year": 2004, "pages": 782,  "rating": 4.4},
    {"title": "Uprooted",                      "author": "Naomi Novik",               "genre": "Fantasy",         "isbn": "9780804179034", "year": 2015, "pages": 438,  "rating": 4.5},
    {"title": "The Wizard of Earthsea",        "author": "Ursula K. Le Guin",         "genre": "Fantasy",         "isbn": "9780547773742", "year": 1968, "pages": 183,  "rating": 4.5},
    {"title": "Neverwhere",                    "author": "Neil Gaiman",               "genre": "Fantasy",         "isbn": "9780380789016", "year": 1996, "pages": 370,  "rating": 4.5},
    {"title": "Gardens of the Moon",          "author": "Steven Erikson",             "genre": "Fantasy",         "isbn": "9780765348784", "year": 1999, "pages": 666,  "rating": 4.3},
    {"title": "The Eye of the World",          "author": "Robert Jordan",             "genre": "Fantasy",         "isbn": "9780812511819", "year": 1990, "pages": 782,  "rating": 4.6},

    # Thriller
    {"title": "The Da Vinci Code",             "author": "Dan Brown",                 "genre": "Thriller",        "isbn": "9780307474278", "year": 2003, "pages": 454,  "rating": 4.2},
    {"title": "The Firm",                      "author": "John Grisham",              "genre": "Thriller",        "isbn": "9780440245926", "year": 1991, "pages": 421,  "rating": 4.3},
    {"title": "Jack Reacher: Killing Floor",   "author": "Lee Child",                 "genre": "Thriller",        "isbn": "9780515153651", "year": 1997, "pages": 507,  "rating": 4.4},
    {"title": "The Hunt for Red October",      "author": "Tom Clancy",                "genre": "Thriller",        "isbn": "9780425133484", "year": 1984, "pages": 387,  "rating": 4.5},
    {"title": "The Pelican Brief",             "author": "John Grisham",              "genre": "Thriller",        "isbn": "9780440245933", "year": 1992, "pages": 378,  "rating": 4.3},
    {"title": "The Bourne Identity",           "author": "Robert Ludlum",             "genre": "Thriller",        "isbn": "9780553260788", "year": 1980, "pages": 535,  "rating": 4.4},
    {"title": "I Am Pilgrim",                  "author": "Terry Hayes",               "genre": "Thriller",        "isbn": "9781451697148", "year": 2013, "pages": 613,  "rating": 4.5},
    {"title": "The Girl in the Spider's Web",  "author": "David Lagercrantz",         "genre": "Thriller",        "isbn": "9780385354288", "year": 2015, "pages": 400,  "rating": 4.2},
    {"title": "The Spy Who Came in from Cold", "author": "John le Carré",             "genre": "Thriller",        "isbn": "9780143124757", "year": 1963, "pages": 224,  "rating": 4.4},
    {"title": "The Lincoln Lawyer",            "author": "Michael Connelly",          "genre": "Thriller",        "isbn": "9780316734936", "year": 2005, "pages": 404,  "rating": 4.4},
    {"title": "No Country for Old Men",        "author": "Cormac McCarthy",           "genre": "Thriller",        "isbn": "9780307387899", "year": 2005, "pages": 309,  "rating": 4.4},
    {"title": "The Silence of the Lambs",      "author": "Thomas Harris",             "genre": "Thriller",        "isbn": "9780312924584", "year": 1988, "pages": 367,  "rating": 4.6},
    {"title": "Alex Cross Run",                "author": "James Patterson",           "genre": "Thriller",        "isbn": "9780316097444", "year": 2013, "pages": 373,  "rating": 4.2},
    {"title": "The Broker",                    "author": "John Grisham",              "genre": "Thriller",        "isbn": "9780385510455", "year": 2005, "pages": 357,  "rating": 4.1},
    {"title": "Tell No One",                   "author": "Harlan Coben",              "genre": "Thriller",        "isbn": "9780440245926", "year": 2001, "pages": 305,  "rating": 4.3},
    {"title": "The Girl Before",               "author": "JP Delaney",                "genre": "Thriller",        "isbn": "9781101973165", "year": 2016, "pages": 320,  "rating": 4.0},
    {"title": "Into the Water",                "author": "Paula Hawkins",             "genre": "Thriller",        "isbn": "9780735211208", "year": 2017, "pages": 386,  "rating": 3.9},
    {"title": "The Couple Next Door",          "author": "Shari Lapena",              "genre": "Thriller",        "isbn": "9780525432685", "year": 2016, "pages": 320,  "rating": 4.1},
    {"title": "The Woman in the Window",       "author": "A.J. Finn",                 "genre": "Thriller",        "isbn": "9780062678416", "year": 2018, "pages": 427,  "rating": 4.0},
    {"title": "The Chain",                     "author": "Adrian McKinty",            "genre": "Thriller",        "isbn": "9780316531269", "year": 2019, "pages": 368,  "rating": 4.3},

    # History
    {"title": "Sapiens",                       "author": "Yuval Noah Harari",         "genre": "History",         "isbn": "9780062316097", "year": 2011, "pages": 443,  "rating": 4.7},
    {"title": "Guns Germs and Steel",          "author": "Jared Diamond",             "genre": "History",         "isbn": "9780393317558", "year": 1997, "pages": 480,  "rating": 4.5},
    {"title": "The Diary of a Young Girl",     "author": "Anne Frank",                "genre": "History",         "isbn": "9780553296983", "year": 1947, "pages": 283,  "rating": 4.8},
    {"title": "Educated",                      "author": "Tara Westover",             "genre": "History",         "isbn": "9780399590504", "year": 2018, "pages": 334,  "rating": 4.7},
    {"title": "The Warmth of Other Suns",      "author": "Isabel Wilkerson",          "genre": "History",         "isbn": "9780679444329", "year": 2010, "pages": 622,  "rating": 4.8},
    {"title": "Team of Rivals",                "author": "Doris Kearns Goodwin",      "genre": "History",         "isbn": "9780684824901", "year": 2005, "pages": 944,  "rating": 4.7},
    {"title": "The Wright Brothers",           "author": "David McCullough",          "genre": "History",         "isbn": "9781476728742", "year": 2015, "pages": 336,  "rating": 4.6},
    {"title": "Alexander Hamilton",            "author": "Ron Chernow",               "genre": "History",         "isbn": "9780143034759", "year": 2004, "pages": 818,  "rating": 4.7},
    {"title": "1776",                          "author": "David McCullough",          "genre": "History",         "isbn": "9780743226721", "year": 2005, "pages": 386,  "rating": 4.6},
    {"title": "The Rise and Fall of Third Reich","author": "William L. Shirer",       "genre": "History",         "isbn": "9781451651683", "year": 1960, "pages": 1280, "rating": 4.7},
    {"title": "Homage to Catalonia",           "author": "George Orwell",             "genre": "History",         "isbn": "9780156421171", "year": 1938, "pages": 232,  "rating": 4.5},
    {"title": "The Silk Roads",                "author": "Peter Frankopan",           "genre": "History",         "isbn": "9781101912379", "year": 2015, "pages": 645,  "rating": 4.5},
    {"title": "SPQR",                          "author": "Mary Beard",                "genre": "History",         "isbn": "9780871404237", "year": 2015, "pages": 608,  "rating": 4.4},
    {"title": "The Guns of August",            "author": "Barbara Tuchman",           "genre": "History",         "isbn": "9780345386236", "year": 1962, "pages": 511,  "rating": 4.6},
    {"title": "Stalingrad",                    "author": "Antony Beevor",             "genre": "History",         "isbn": "9780140284584", "year": 1998, "pages": 494,  "rating": 4.7},
    {"title": "The Storm of War",              "author": "Andrew Roberts",            "genre": "History",         "isbn": "9780061228599", "year": 2009, "pages": 672,  "rating": 4.5},
    {"title": "Postwar",                       "author": "Tony Judt",                 "genre": "History",         "isbn": "9780143037750", "year": 2005, "pages": 933,  "rating": 4.6},
    {"title": "The Making of the Atomic Bomb", "author": "Richard Rhodes",            "genre": "History",         "isbn": "9781451677614", "year": 1986, "pages": 886,  "rating": 4.7},
    {"title": "Longitude",                     "author": "Dava Sobel",                "genre": "History",         "isbn": "9780802713124", "year": 1995, "pages": 184,  "rating": 4.4},
    {"title": "The Immortal Life of Henrietta","author": "Rebecca Skloot",            "genre": "History",         "isbn": "9781400052189", "year": 2010, "pages": 381,  "rating": 4.6},

    # Self-Help
    {"title": "Atomic Habits",                 "author": "James Clear",               "genre": "Self-Help",       "isbn": "9780735211292", "year": 2018, "pages": 320,  "rating": 4.8},
    {"title": "The 7 Habits of Highly Effective People","author": "Stephen Covey",    "genre": "Self-Help",       "isbn": "9780743269513", "year": 1989, "pages": 381,  "rating": 4.6},
    {"title": "How to Win Friends",            "author": "Dale Carnegie",             "genre": "Self-Help",       "isbn": "9780671027032", "year": 1936, "pages": 291,  "rating": 4.6},
    {"title": "Think and Grow Rich",           "author": "Napoleon Hill",             "genre": "Self-Help",       "isbn": "9781585424337", "year": 1937, "pages": 238,  "rating": 4.5},
    {"title": "The Power of Now",              "author": "Eckhart Tolle",             "genre": "Self-Help",       "isbn": "9781577314806", "year": 1997, "pages": 236,  "rating": 4.5},
    {"title": "Man's Search for Meaning",      "author": "Viktor E. Frankl",          "genre": "Self-Help",       "isbn": "9780807014271", "year": 1946, "pages": 165,  "rating": 4.8},
    {"title": "The Subtle Art of Not Giving",  "author": "Mark Manson",               "genre": "Self-Help",       "isbn": "9780062457714", "year": 2016, "pages": 212,  "rating": 4.4},
    {"title": "Daring Greatly",                "author": "Brené Brown",               "genre": "Self-Help",       "isbn": "9781592408412", "year": 2012, "pages": 320,  "rating": 4.5},
    {"title": "The Four Agreements",           "author": "Don Miguel Ruiz",           "genre": "Self-Help",       "isbn": "9781878424310", "year": 1997, "pages": 160,  "rating": 4.6},
    {"title": "Start with Why",                "author": "Simon Sinek",               "genre": "Self-Help",       "isbn": "9781591846444", "year": 2009, "pages": 256,  "rating": 4.5},
    {"title": "Mindset",                       "author": "Carol S. Dweck",            "genre": "Self-Help",       "isbn": "9780345472328", "year": 2006, "pages": 277,  "rating": 4.5},
    {"title": "The Miracle Morning",           "author": "Hal Elrod",                 "genre": "Self-Help",       "isbn": "9780979019715", "year": 2012, "pages": 204,  "rating": 4.4},
    {"title": "You Are a Badass",              "author": "Jen Sincero",               "genre": "Self-Help",       "isbn": "9780762447695", "year": 2013, "pages": 256,  "rating": 4.4},
    {"title": "The Life-Changing Magic",       "author": "Marie Kondō",               "genre": "Self-Help",       "isbn": "9781607747307", "year": 2011, "pages": 226,  "rating": 4.3},
    {"title": "Grit",                          "author": "Angela Duckworth",          "genre": "Self-Help",       "isbn": "9781501111105", "year": 2016, "pages": 352,  "rating": 4.4},
    {"title": "Essentialism",                  "author": "Greg McKeown",              "genre": "Self-Help",       "isbn": "9780804137386", "year": 2014, "pages": 260,  "rating": 4.5},
    {"title": "Deep Work",                     "author": "Cal Newport",               "genre": "Self-Help",       "isbn": "9781455586691", "year": 2016, "pages": 296,  "rating": 4.6},
    {"title": "The Compound Effect",           "author": "Darren Hardy",              "genre": "Self-Help",       "isbn": "9781593157142", "year": 2010, "pages": 208,  "rating": 4.5},
    {"title": "Thinking Fast and Slow",        "author": "Daniel Kahneman",           "genre": "Self-Help",       "isbn": "9780374533557", "year": 2011, "pages": 499,  "rating": 4.6},
    {"title": "The Obstacle is the Way",       "author": "Ryan Holiday",              "genre": "Self-Help",       "isbn": "9781591846352", "year": 2014, "pages": 224,  "rating": 4.6},

    # Biography
    {"title": "Steve Jobs",                    "author": "Walter Isaacson",           "genre": "Biography",       "isbn": "9781451648539", "year": 2011, "pages": 630,  "rating": 4.6},
    {"title": "Long Walk to Freedom",          "author": "Nelson Mandela",            "genre": "Biography",       "isbn": "9780316548182", "year": 1994, "pages": 656,  "rating": 4.8},
    {"title": "The Story of My Experiments",   "author": "Mahatma Gandhi",            "genre": "Biography",       "isbn": "9780807059098", "year": 1927, "pages": 528,  "rating": 4.6},
    {"title": "Leonardo da Vinci",             "author": "Walter Isaacson",           "genre": "Biography",       "isbn": "9781501139154", "year": 2017, "pages": 624,  "rating": 4.7},
    {"title": "The Diary of a Young Girl",     "author": "Anne Frank",                "genre": "Biography",       "isbn": "9780553296983", "year": 1947, "pages": 283,  "rating": 4.8},
    {"title": "I Know Why the Caged Bird Sings","author": "Maya Angelou",             "genre": "Biography",       "isbn": "9780345514400", "year": 1969, "pages": 289,  "rating": 4.7},
    {"title": "Born a Crime",                  "author": "Trevor Noah",               "genre": "Biography",       "isbn": "9780399588174", "year": 2016, "pages": 304,  "rating": 4.8},
    {"title": "The Glass Castle",              "author": "Jeannette Walls",           "genre": "Biography",       "isbn": "9780743247542", "year": 2005, "pages": 288,  "rating": 4.6},
    {"title": "Becoming",                      "author": "Michelle Obama",            "genre": "Biography",       "isbn": "9781524763138", "year": 2018, "pages": 448,  "rating": 4.8},
    {"title": "Open",                          "author": "Andre Agassi",              "genre": "Biography",       "isbn": "9780307388407", "year": 2009, "pages": 385,  "rating": 4.7},
    {"title": "The Story of Art",              "author": "E.H. Gombrich",             "genre": "Biography",       "isbn": "9780714832470", "year": 1950, "pages": 688,  "rating": 4.7},
    {"title": "When Breath Becomes Air",       "author": "Paul Kalanithi",            "genre": "Biography",       "isbn": "9780812988406", "year": 2016, "pages": 228,  "rating": 4.8},
    {"title": "Hillbilly Elegy",               "author": "J.D. Vance",                "genre": "Biography",       "isbn": "9780062300546", "year": 2016, "pages": 261,  "rating": 4.2},
    {"title": "The Innovators",                "author": "Walter Isaacson",           "genre": "Biography",       "isbn": "9781476708706", "year": 2014, "pages": 542,  "rating": 4.6},
    {"title": "Einstein: His Life and Universe","author": "Walter Isaacson",          "genre": "Biography",       "isbn": "9780743264747", "year": 2007, "pages": 675,  "rating": 4.6},
    {"title": "Just Kids",                     "author": "Patti Smith",               "genre": "Biography",       "isbn": "9780060936228", "year": 2010, "pages": 294,  "rating": 4.6},
    {"title": "The Autobiography of Malcolm X","author": "Malcolm X",                 "genre": "Biography",       "isbn": "9780345376718", "year": 1965, "pages": 500,  "rating": 4.8},
    {"title": "A Moveable Feast",              "author": "Ernest Hemingway",          "genre": "Biography",       "isbn": "9781476787954", "year": 1964, "pages": 211,  "rating": 4.5},
    {"title": "The Year of Magical Thinking",  "author": "Joan Didion",               "genre": "Biography",       "isbn": "9781400078431", "year": 2005, "pages": 227,  "rating": 4.5},
    {"title": "Night",                         "author": "Elie Wiesel",               "genre": "Biography",       "isbn": "9780374500016", "year": 1960, "pages": 120,  "rating": 4.8},

    # Philosophy
    {"title": "Meditations",                   "author": "Marcus Aurelius",           "genre": "Philosophy",      "isbn": "9780140449334", "year": 180,  "pages": 254,  "rating": 4.8},
    {"title": "The Republic",                  "author": "Plato",                     "genre": "Philosophy",      "isbn": "9780140455113", "year": -380, "pages": 416,  "rating": 4.5},
    {"title": "Nicomachean Ethics",            "author": "Aristotle",                 "genre": "Philosophy",      "isbn": "9780140449495", "year": -350, "pages": 329,  "rating": 4.4},
    {"title": "Beyond Good and Evil",          "author": "Friedrich Nietzsche",       "genre": "Philosophy",      "isbn": "9780679724650", "year": 1886, "pages": 240,  "rating": 4.5},
    {"title": "Being and Time",                "author": "Martin Heidegger",          "genre": "Philosophy",      "isbn": "9780061575594", "year": 1927, "pages": 589,  "rating": 4.3},
    {"title": "The Second Sex",                "author": "Simone de Beauvoir",        "genre": "Philosophy",      "isbn": "9780679724513", "year": 1949, "pages": 800,  "rating": 4.5},
    {"title": "Critique of Pure Reason",       "author": "Immanuel Kant",             "genre": "Philosophy",      "isbn": "9780521657297", "year": 1781, "pages": 785,  "rating": 4.3},
    {"title": "The Stranger",                  "author": "Albert Camus",              "genre": "Philosophy",      "isbn": "9780679720201", "year": 1942, "pages": 159,  "rating": 4.5},
    {"title": "Thus Spoke Zarathustra",        "author": "Friedrich Nietzsche",       "genre": "Philosophy",      "isbn": "9780140441185", "year": 1883, "pages": 352,  "rating": 4.5},
    {"title": "The Problems of Philosophy",    "author": "Bertrand Russell",          "genre": "Philosophy",      "isbn": "9780195002119", "year": 1912, "pages": 167,  "rating": 4.3},
    {"title": "Discourse on Method",           "author": "René Descartes",            "genre": "Philosophy",      "isbn": "9780140442069", "year": 1637, "pages": 93,   "rating": 4.2},
    {"title": "The Social Contract",           "author": "Jean-Jacques Rousseau",     "genre": "Philosophy",      "isbn": "9780140442014", "year": 1762, "pages": 168,  "rating": 4.3},
    {"title": "Leviathan",                     "author": "Thomas Hobbes",             "genre": "Philosophy",      "isbn": "9780140431957", "year": 1651, "pages": 736,  "rating": 4.2},
    {"title": "The Prince",                    "author": "Niccolò Machiavelli",       "genre": "Philosophy",      "isbn": "9780140449150", "year": 1532, "pages": 140,  "rating": 4.4},
    {"title": "Utilitarianism",                "author": "John Stuart Mill",          "genre": "Philosophy",      "isbn": "9780140432725", "year": 1863, "pages": 95,   "rating": 4.2},
    {"title": "The Myth of Sisyphus",          "author": "Albert Camus",              "genre": "Philosophy",      "isbn": "9780679733737", "year": 1942, "pages": 212,  "rating": 4.5},
    {"title": "Phenomenology of Spirit",       "author": "G.W.F. Hegel",             "genre": "Philosophy",      "isbn": "9780198245971", "year": 1807, "pages": 591,  "rating": 4.1},
    {"title": "On the Genealogy of Morality",  "author": "Friedrich Nietzsche",       "genre": "Philosophy",      "isbn": "9780521694223", "year": 1887, "pages": 208,  "rating": 4.4},
    {"title": "The Tao Te Ching",              "author": "Laozi",                     "genre": "Philosophy",      "isbn": "9780140441314", "year": -600, "pages": 109,  "rating": 4.6},
    {"title": "Existentialism is a Humanism",  "author": "Jean-Paul Sartre",          "genre": "Philosophy",      "isbn": "9780300115468", "year": 1946, "pages": 97,   "rating": 4.4},
]

DESCRIPTIONS = {
    "Fiction":        "A compelling work of literary fiction that explores the depths of human experience through vivid characters and powerful storytelling.",
    "Science Fiction":"A groundbreaking science fiction work that pushes the boundaries of imagination and explores the future of humanity.",
    "Mystery":        "A gripping mystery that keeps you on the edge of your seat with clever twists and a satisfying resolution.",
    "Romance":        "A beautifully written romance that captures the complexity of love and the courage it takes to follow your heart.",
    "Fantasy":        "An epic fantasy filled with rich world-building, unforgettable characters, and a story that will stay with you forever.",
    "Thriller":       "A pulse-pounding thriller with relentless tension, high stakes, and a plot that never lets you catch your breath.",
    "History":        "A meticulously researched historical work that brings the past to life with vivid detail and compelling narrative.",
    "Self-Help":      "A transformative guide packed with practical wisdom and actionable insights to help you live a better life.",
    "Biography":      "An intimate and revealing portrait of a remarkable life told with depth, honesty, and profound insight.",
    "Philosophy":     "A profound philosophical work that challenges your assumptions and expands your understanding of existence.",
}


def generate_cover(isbn):
    return f"https://covers.openlibrary.org/b/isbn/{isbn}-L.jpg"


def generate_pdf_url(title, author):
    """Generate a link to book on Open Library - simplified search"""
    # Combine title and author for a simple search query
    search_query = f"{title} {author}".lower().replace(" ", "+")
    # Use simple search without field prefixes
    return f"https://openlibrary.org/search?q={search_query}"


def seed_books():
    with app.app_context():
        Book.query.delete()

        books = []

        # ── Step 1: Add all 200 real books ──
        for b in REAL_BOOKS:
            book = Book(
                title       = b["title"],
                author      = b["author"],
                genre       = b["genre"],
                description = DESCRIPTIONS[b["genre"]],
                cover_url   = generate_cover(b["isbn"]),
                read_url    = generate_pdf_url(b["title"], b["author"]),
                rating      = b["rating"],
                pages       = b["pages"],
                year        = b["year"],
            )
            books.append(book)

        # ── Step 2: Generate 800 unique extra books ──
        EXTRA_TITLES = [
            "The Lost World", "Echoes of Time", "Shadow Kingdom", "The Forgotten Path",
            "Beyond the Horizon", "The Hidden Truth", "Whispers in the Dark", "The Final Chapter",
            "A New Beginning", "The Last Stand", "Into the Unknown", "The Broken Promise",
            "The Silent Storm", "Against the Odds", "The Golden Age", "The Dark Passage",
            "The Wandering Star", "The Perfect Storm", "The Long Road", "The Inner Circle",
            "The Outer Limits", "The Rising Tide", "The Fallen Hero", "The Lost City",
            "The Ancient Secret", "The Last Hope", "The First Light", "The Second Chance",
            "The Third Door", "The Fourth Wall", "The Fifth Element", "The Sixth Sense",
            "The Seventh Son", "The Eighth Day", "The Ninth Life", "The Tenth Circle",
            "Midnight Hour", "Silver Lining", "Golden Gate", "Iron Will",
            "Stone Cold", "Fire and Ice", "Wind and Rain", "Earth and Sky",
            "Blood and Sand", "Smoke and Mirrors", "Salt and Pepper", "Black and White",
            "Light and Dark", "Day and Night", "Past and Future", "Here and Now",
            "Near and Far", "High and Low", "Fast and Slow", "Young and Old",
            "Lost and Found", "Rise and Fall", "War and Peace", "Love and Hate",
            "Hope and Fear", "Truth and Lies", "Life and Death", "Good and Evil",
            "Heaven and Earth", "Mind and Soul", "Heart and Mind", "Body and Spirit",
            "Time and Space", "Chaos and Order", "Freedom and Justice", "Power and Glory",
            "Pride and Honor", "Courage and Cowardice", "Wisdom and Folly", "Faith and Doubt",
            "Memory and Dream", "Reality and Illusion", "Silence and Sound", "Motion and Rest",
        ]

        EXTRA_AUTHORS = {
            "Fiction":        ["Virginia Woolf", "James Joyce", "William Faulkner", "Edith Wharton", "Thomas Hardy"],
            "Science Fiction":["Greg Bear", "David Brin", "Larry Niven", "Poul Anderson", "Frederik Pohl"],
            "Mystery":        ["P.D. James", "Ruth Rendell", "Sara Paretsky", "Sue Grafton", "Val McDermid"],
            "Romance":        ["Nora Roberts", "Lisa Kleypas", "Julia Quinn", "Kresley Cole", "Sylvia Day"],
            "Fantasy":        ["Terry Brooks", "David Eddings", "Raymond Feist", "Tad Williams", "Kate Elliott"],
            "Thriller":       ["Vince Flynn", "Brad Thor", "Daniel Silva", "Clive Cussler", "Frederick Forsyth"],
            "History":        ["Anthony Beevor", "Max Hastings", "John Keegan", "Martin Gilbert", "Orlando Figes"],
            "Self-Help":      ["Tony Robbins", "Robin Sharma", "Brian Tracy", "Jack Canfield", "Wayne Dyer"],
            "Biography":      ["Robert Caro", "Edmund Morris", "David Nasaw", "Jean Edward Smith", "A. Scott Berg"],
            "Philosophy":     ["Peter Singer", "Derek Parfit", "Thomas Nagel", "John Rawls", "Robert Nozick"],
        }

        genres    = list(DESCRIPTIONS.keys())
        idx       = 0
        per_genre = 800 // len(genres)   # 80 extra per genre

        for genre in genres:
            authors = EXTRA_AUTHORS[genre]
            for i in range(per_genre):
                title  = f"{EXTRA_TITLES[idx % len(EXTRA_TITLES)]}: {genre} Edition {i + 1}"
                author = authors[i % len(authors)]
                # Use a real ISBN from same genre for cover variety
                same_genre_books = [b for b in REAL_BOOKS if b["genre"] == genre]
                isbn   = same_genre_books[i % len(same_genre_books)]["isbn"]
                idx   += 1

                book = Book(
                    title       = title,
                    author      = author,
                    genre       = genre,
                    description = DESCRIPTIONS[genre],
                    cover_url   = generate_cover(isbn),
                    rating      = round(random.uniform(3.2, 4.9), 1),
                    pages       = random.randint(150, 900),
                    year        = random.randint(1950, 2024),
                )
                books.append(book)

        db.session.bulk_save_objects(books)
        db.session.commit()
        print(f"✅ Seeded {len(books)} unique books with real covers!")

if __name__ == "__main__":
    seed_books()