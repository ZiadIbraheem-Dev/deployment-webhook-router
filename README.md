HOW TO TEST:
    1.Install flask/requests using (pip install flask requests)
    2.Copy The Files And Make Sure To Place Them In The Same Folder
    3.Run "deployment_webhook.py" in a terminal
    4.Run "deployment_post.py" in another terminal
    5.You should recieve data in the terminal and notice 2 files have been automatically created
    6.These 2 files are the database and the log
"PERSONAL NOTES"
This is a project I built to train on webhooks, API requests, logging, sqlite3, parsing data and using git/github. I learned new things such as 
boolean are a subclass of integers, sqlite3 module doesn't allow placeholders for table and columns names and that finally always
excutes even if there is a return statement somewhere else. 
One really annoying proplem I faced was that API key always got rejected for some reason; turns out that flask checks for underscore in
headers key; if found it skips that iteration, because an underscore in http url creates ambiguity.
