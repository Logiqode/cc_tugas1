```
+---------------------------+
|      HOST MACHINE         |
|                           |
|   [ Web Browser ]         |
|          |                |
|          | 1. HTTP POST   | (e.g., "2+2=4")
|          | http://localhost:8008
|          v                |
|   [ Host Port 8008 ]      |
|          |                |
|          | 2. Port Forward (-p 8008:8008)
|          |                |
|  +-------v----------------+--------------------------+
|  | DOCKER CONTAINER (calculator-app)                 |
|  |                                                   |
|  |  [ Container Port 8008 ]                          |
|  |           |                                       |
|  |           v                                       |
|  |  [ python3 server.py ] (Custom Backend Script)    |
|  |           |                                       |
|  |           | 3. Writes data                        |
|  |           v                                       |
|  |  [ /app/history.txt ]  (Internal Container Path)  |
|  +-----------+---------------------------------------+
|              |
|              | 4. Volume Mount (-v ./files:/app)
|              v
|   [ ./files/history.txt ] (Persistent Host Storage)
|                           |
+---------------------------+
```
