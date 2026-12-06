# Tate-Art-Collection-Explorer
Tate Art Collection Explorer: Python &amp; MongoDB Search Tools for Artworks and Artists | PyMongo, NoSQL

Built two command-line tools in Python and PyMongo to explore the Tate Gallery's open collection in MongoDB: a multi-criteria artwork search, and an artist profile lookup that lists only the works the person actually created.

# CONTEXT
The Tate dataset holds artists and artworks as JSON documents, with nested fields such as contributors, movements and a hierarchical subject tree.

# MY ROLE
I wrote both scripts and the MongoDB queries and indexes.

# WHAT I DID
• Artwork search: asked for an artist, medium and title keyword, combined them with $and and case-insensitive regex, and printed the first five matches with title, date, medium, contributors and subjects
• Subject display: wrote a recursive function that walks the nested subject tree and flattens it into a list of names
• Artist profile: took a name in "Surname, Firstname" form and displayed full name, gender, birth place, birth year and movements
• Artwork list: queried the artworks collection through the contributors array, keeping only works where the person's role is "artist", so portraits of them or restorations by them are excluded
• Handled empty results with "N/A"

RESULTS
• Both tools run against a local MongoDB with the Tate collections loaded

TECH STACK
Python, PyMongo, MongoDB (find, $regex, $and, $in), recursion
