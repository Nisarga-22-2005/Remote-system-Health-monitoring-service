Remote System Health Monitoring Service

Project Title  
Remote System Health Monitoring Service using Socket Programming

Abstract  
This project is a client-server based system developed using Python socket programming. It collects system performance metrics such as CPU usage, RAM usage, and disk usage from multiple clients and sends them to a central server. The server processes the data in real time, checks threshold limits, and generates alerts when values exceed predefined limits. It also provides periodic summary reports of all connected nodes.

Objective  
The main objective of this project is to monitor system health in real time using network communication and to implement client-server communication using socket programming.

Technologies Used  
Python, Socket Programming, Threading, psutil, JSON, SSL

System Description  
The system consists of a client and a server. The client collects system performance data and sends it to the server using UDP sockets. The server receives the data, stores it, and checks whether the values exceed threshold limits. If any value exceeds the limit, an alert is generated. The server also displays a summary of all connected nodes at regular intervals.

Modules  
1. Client Module  
The client collects CPU, RAM, and disk usage using the psutil library and sends the data to the server every 5 seconds.

2. Server Module  
The server receives data from multiple clients, processes it, checks threshold values, and generates alerts. It also maintains a summary of all active nodes.

3. SSL Module (Optional)  
SSL is used for secure communication between client and server using TCP sockets.

Threshold Values  
CPU usage greater than 80 percent  
RAM usage greater than 85 percent  
Disk usage greater than 90 percent  

How to Run  
Server  
python server.py  

Client  
python client.py  

SSL Server  
python ssl_server.py  

SSL Client  
python ssl_client.py  

Output  
The system shows real time system metrics, alert messages when thresholds are exceeded, and periodic summary reports on the server side.

Result  
The project successfully monitors system health in real time and demonstrates effective client-server communication using socket programming.

Conclusion  
This project helps in understanding socket programming, network communication, and real time monitoring systems. It also demonstrates how multiple clients can be handled using a single server.
