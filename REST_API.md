REST API- Representational State Transfer Application
-Is a way for two applications to communicate with each other over HTTP.

example: Transport availability  Application

   -Application requests Transport information from a server.               
   -The server process the request
   -The server sends Transport data back, usually in json formate.
   -application displays the available Transport. 

   REAL TIME EX:

   client (YOU): Enter chennai to tirunelveli in the app
   API REQUEST : The app sends a request to the transport server.
   SERVER      : Checks the available buses, timing and seats in its database.
   API RESPONSE: The server sends the result in JSON format.
   APPLICATION : Displays the available buses to you. 

   HTTP METHODS:

   GET    - Retrive data
   POST   - Create new data
   PUT    - Update existing data
   DELETE - Delete data

   REQUEST: WE use the requests library to communicate with an API.
   Request and response methods:
   -requests.get()       : sends a GET request.
   -response             : stores the server's response.
   -response.ststus_code : gives the HTTP status code
   -response.json()      : converts json response into python data.
   -response.text        : Get response body as text
   -response.headers     : Access response headers
   -response.url         : Get final response url
   -response.raise_for status():Raise an exception for unsuccessful HTTP status code

   HTTP STATUS CODES:

   200 - OK OR SUCCESS         (request was successful)
   201 - CREATED               (new data created successfuly)
   400 - Bad request           (The request is incorrect)
   401 - Unauthorized          (you are not authorized - (not having APIKEY))
   403 - Forbidden             (you have the key but not the permission)
   404 - Not Found             (The request resource does not exist)
   500 - Internal Server Error (The problem is on the server side not your code)

API ENDPOINT:
An end point is a specific URL through which we access a resource.

example:https://example.com/api/students 
       -https       : communication protocol
       -example.com : server/domain
       -api/students: endpoint/resource path

REQUEST COMPONENTS:

     -URL             : where the request is sent
     -Method          : what operation perform
     -Headers         : Additional information, such content type and authorization
     -Body            : data sent to the server 
     -Query parameters: Used to filter or control results
RESPONSE COMPONENTS:
     - Status code
     - Headers
     - Response body

JSON: JAVASCRIPT OBJECT NOTATION
   - It's a common data format used to exchange information between applications.
   {
    "name":"aaa"
    "dept":"AI"
   }


