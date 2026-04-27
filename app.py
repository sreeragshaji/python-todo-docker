from flask import Flask, render_template, request, redirect



app = Flask(__name__)



# List to store tasks in memory [cite: 7]

todos = []



@app.route('/')

def index():

    # Everything inside this function MUST be indented by 4 spaces

    html = """

    <html>

    <head><title>Python Todo App</title></head>

    <body>

        <h1>Todo List</h1>

        <form action="/add" method="post">

            <input name="todo" placeholder="Enter a new task" required>

            <button type="submit">Add Task</button>

        </form>

        <ul>

    """

    for i, todo in enumerate(todos):

        # This is inside a 'for' loop, so it is indented further

        html += f"<li>{todo} <button>Complete</button> <a href='/delete/{i}'><button>Delete</button></a></li>"

    

    html += """

        </ul>

    </body>

    </html>

    """

    return html



@app.route('/add', methods=['POST'])

def add():

    # Retrieve the task from the form input named 'todo' [cite: 9]

    todo = request.form.get('todo')
    if todo:
        todos.append(todo) # Indented because it is inside the 'if'
    return redirect('/')

@app.route('/delete/<int:index>')
def delete(index):
    # Remove task if the index exists [cite: 11]
    if 0 <= index < len(todos):
        todos.pop(index)
    return redirect('/')

if __name__ == "__main__":
    # This runs the app on port 5000 as required [cite: 29, 30, 40]
    app.run(host='0.0.0.0', port=5000)
