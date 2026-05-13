import flask from Flask,jsonify,request

app=Flask(__name__)
CORS(app)

courses = [
   {"id":1, "title", "DevOps Engineering", "instructor":"Memoona Amjad"},
   {"id":2, "title", "Software Engineering", "instructor":"Dr. Adnan Shah:"}]

@app.route('/api/health',methods=['GET'])
def health_check():
	return jsonify({"status":"ok"}), 200

@app.route('/api/courses' ,methods=['GET'])
def get_courses(courses):
	return jsonify(courses), 200

@app.route('/api/courses/<int:id>', methods=['GET'])
def add_student(id):
	student= next((for s in s if student['id']==id),None)
	if student:
		return
	return jsonify({'message':'Student Not Found'}), 

@app.route('/api/courses/', methods=['GET'])
def update_course(



if __name__ = '__main__'
	app.run(debug=True,host='0.0.0.0',port='5000)
