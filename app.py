import flask from Flask, jsonify, request

app=Flask(__name__)
CORS(app)

courses = [
   {"id":1, "title":"DevOps Engineering", "instructor":"Memoona Amjad"},
   {"id":2, "title" :"Software Engineering", "instructor":"Dr. Adnan Shah:"}]

@app.route('/api/health',methods=['GET'])
def health_check():
	return jsonify({"status":"ok"}), 200

@app.route('/api/courses' ,methods=['GET'])
def get_courses(courses):
	return jsonify(courses), 200

@app.route('/api/courses/<int:id>', methods=['GET'])
def add_student(id):
	student= next(for s in s if student['id']==id)
	if student:
		return
	return jsonify({'message':'Course Not Found'}), 404

@app.route('/api/courses/', methods=['POST'])
def add_course():
	course=data.get_request(courses)


	return jsonify(newcourse), 201

@app.route('/api/courses/<int:id>',methods=['PUT'])
def update_course():

	return jsonify(courses), 200

@app.route('/api/courses/<int:id>',methods=['DELETE'])

if __name__ == '__main__':
	app.run(debug=True,host='0.0.0.0',port='5000)