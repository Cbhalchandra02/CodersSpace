import pbs
import json

JSON_FILE_PATH = "C:\\Users\\yash\\Downloads\\result.json"

e = pbs.event()

try:
    j = e.job

    # Read priority from the provided JSON file
    file = open(JSON_FILE_PATH, 'r')
    priorities = json.load(file)
    file.close()

    # Get user's priority, default to 200 (highest) if not found
    user_priority = priorities.get(j.User, 200)

    # Assign the user's priority to j.Priority
    j.Priority = user_priority

    # Add server_priv to the Resource_List
    if 'Resource_List' not in j.attribs:
        j.Resource_List = {}
    j.Resource_List['server_priv'] = True

    e.accept()

except SystemExit:
    pass

except Exception as e:
    # Reject the event if any other exception occurs
    error_msg = f"Failed to set job priority: {str(e)}"
    e.reject(error_msg)
