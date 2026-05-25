from flask import Flask, render_template, request

app = Flask(__name__)

career_data = {

    "ai engineer": {

        "skills": [
            "Python",
            "Machine Learning",
            "Deep Learning",
            "Data Structures",
            "TensorFlow"
        ],

        "projects": [
            "AI Chatbot",
            "Image Classifier",
            "Recommendation System"
        ],

        "roadmap": [
            "Learn Python basics",
            "Master data structures",
            "Study machine learning",
            "Build AI projects",
            "Learn deep learning frameworks"
        ],

        "youtube": [
            ["Python Full Course", "https://youtu.be/_uQrJ0TkZlc"],
            ["Machine Learning Roadmap", "https://youtu.be/i_LwzRVP7bg"],
            ["Deep Learning Basics", "https://youtu.be/aircAruvnKk"]
        ],

        "tips": "Build projects consistently and practice problem solving."
    },

    "web developer": {

        "skills": [
            "HTML",
            "CSS",
            "JavaScript",
            "Flask",
            "React"
        ],

        "projects": [
            "Portfolio Website",
            "Blog App",
            "E-commerce Website"
        ],

        "roadmap": [
            "Learn HTML & CSS",
            "Build responsive websites",
            "Learn JavaScript",
            "Study Flask or Node.js",
            "Deploy projects online"
        ],

        "youtube": [
            ["HTML & CSS Crash Course", "https://youtu.be/mU6anWqZJcc"],
            ["JavaScript Full Course", "https://youtu.be/PkZNo7MFNFg"],
            ["Flask Tutorial", "https://youtu.be/Z1RJmh_OqeA"]
        ],

        "tips": "Build real-world projects and focus on responsive design."
    },

    "formula 1 engineer": {

        "skills": [
            "Aerodynamics",
            "Physics",
            "CAD",
            "Data Analysis",
            "Mechanical Engineering"
        ],

        "projects": [
            "F1 Analytics Dashboard",
            "Lap Time Simulator",
            "Race Strategy Visualizer"
        ],

        "roadmap": [
            "Strengthen physics fundamentals",
            "Learn engineering mathematics",
            "Study vehicle aerodynamics",
            "Practice CAD software",
            "Analyze racing telemetry data"
        ],

        "youtube": [
            ["F1 Engineering Explained", "https://youtu.be/SSdsncLXLYs"],
            ["Aerodynamics Basics", "https://youtu.be/edLnZgF9mUg"],
            ["CAD Beginner Tutorial", "https://youtu.be/9P6v8lX9QxM"]
        ],

        "tips": "Strong engineering fundamentals are extremely important."
    }
}

@app.route('/', methods=['GET', 'POST'])
def home():

    result = None

    if request.method == 'POST':

        career = request.form['career'].lower()

        result = career_data.get(career)

    return render_template('index.html', result=result)

if __name__ == '__main__':
   app.run(host='0.0.0.0', port=5000)
