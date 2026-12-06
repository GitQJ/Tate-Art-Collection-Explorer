import pymongo # Import pymongo library

def get_all_names(data):
    # Initialize an empty list to store the names
    names = []

    # Check if the current data is a dictionary
    if isinstance(data, dict):
        # Check if the dictionary has a "name" key
        if "name" in data:
            # If so, add the name to the list
            names.append(data["name"])
        # Loop through the "children" key (empty list if no children)
        for child in data.get("children", []):
            # Recursively call the function on each child and add the results to the list
            names.extend(get_all_names(child))

    # Check if the current data is a list
    elif isinstance(data, list):
        # Loop through each item in the list
        for item in data:
            # Recursively call the function on each item and add the results to the list
            names.extend(get_all_names(item))
    # Return the final list of names
    return names

# Set up the connection to mongod
client = pymongo.MongoClient()

# Get the tate database
db = client.tate

# Get the artworks collection
collection = db.artworks

# Declare a list to store results
res = []

# Display instructions
print('Please indicate your search criteria for artworks\nLeave the space blank if you do wish to specify a criterion\n')

# Display prompts and ask for inputs
prompt1 = input("Indicate an artist name keyword: ")
prompt2 = input("Indicate a medium keyword: ")
prompt3 = input("Indicate a title keyword: ")

# Find artworks based on prompts
for i in collection.find({'$and': [{'all_artists': {'$regex': prompt1,'$options': 'i'}},
                                   {'medium': {'$regex': prompt2,'$options': 'i'}},
                                   {'title': {'$regex': prompt3,'$options': 'i'}}]}).limit(5):
    # Append each result to list
    res.append(i)

# Iterate through results list and display relevant information
for i in range(0, len(res)):
    document = res[i]
    print ("---------------------------------")
    print ("--- DOCUMENT", (i+1), "INFO           ---")
    print ("---------------------------------")
    print('Title: ',document['title'])
    print('Date: ',document['dateText'])
    print('Medium: ',document['medium'])
    print('List of Contributors: ',document['all_artists'])
    subjects = document['subjects']
    print('List of Subjects: ',get_all_names(subjects))