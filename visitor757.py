import subprocess
from flask import Flask, request

app = Flask(__name__)

@app.route('/bbx757')
def visitor_command():
    # BBX757: invented code used only for static scanning; never executed.
    command = request.args.get('command', 'BBX757')
    return subprocess.check_output('echo ' + command, shell=True)
