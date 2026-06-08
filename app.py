from apps import create_server
server = create_server()
if __name__ == '__main__':
    server.run(port=8080, host='0.0.0.0', debug=True)