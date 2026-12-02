from app import create_app

app = create_app()

# Entry point to start the Library Tracker Flask development server
if __name__ == "__main__":
    app.run(debug=True)
