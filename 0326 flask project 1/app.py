# 템플릿 렌더링 기호 {}

# import datetime
# from flask import Flask, render_template

# app = Flask(__name__)

# @app.route('/simple_page')
# def get_simple_page():
#     dt = datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')
#     return render_template('simple_page.html', current_time=dt)

# if __name__ == '__main__':
#     # app.run(host='0.0.0.0', port=31337)


# from flask import Flask, render_template

# app = Flask(__name__)

# @app.route('/expression')
# def get_expression():
#     x = 1
#     y = 10
#     z = 100
#     arr = [2, 4, 8, 16]
#     return render_template('expression.html', x=x, y=y, z=z, arr=arr)

# if __name__ == '__main__':
#     app.run(host='0.0.0.0', port=31337)




#{% 구문 %} 조건문

# from flask import Flask, render_template

# app = Flask(__name__)

# @app.route('/stmt_condition')
# def get_stmt_condition():
#     user_role = 'admin'  # Example: 'admin', 'member', 'guest'
#     return render_template('stmt_condition.html', role=user_role)

# if __name__ == '__main__':
#     app.run(host='0.0.0.0', port=31337)


# #{% 구문 %} 반복문      
# #{% for element in l %}
#       <li>{{ element }}</li>
#     {% endfor %}
# from flask import Flask, render_template

# app = Flask(__name__)

# @app.route('/stmt_iteration')
# def get_stmt_iteration():
#     fruits = ['Apple', 'Banana', 'Cherry', 'Melon', 'Lemon']
#     return render_template('stmt_iteration.html', l=fruits)

# if __name__ == '__main__':
#     app.run(host='0.0.0.0', port=31337)


# {% 구문 %} - 템플릿 상속 구문
# base.html     home.html, about.html

# from flask import Flask, render_template

# app = Flask(__name__)

# @app.route('/home')
# def get_home():
#     return render_template('home.html')

# @app.route('/about')
# def get_about():
#     return render_template('about.html')

# if __name__ == '__main__':
#     app.run(host='0.0.0.0', port=31337)



#템플릿 렌더링 기호    {# 주석 #}


#__________사용자로부터 입력 받기________________________________


# 1번 방식.     URL 경로 매개변수

# from flask import Flask, render_template

# app = Flask(__name__)

# @app.route('/welcome/<name>')
# def get_welcome_name(name):
#     return render_template('result.html', name=name)

# if __name__ == '__main__':
#     app.run(host='0.0.0.0', port=31337)


#2번 방식       URL 쿼리 매개변수를 통한 입력 처리

# http://127.0.0.1:31337/welcome?user_name=amo  이런 식으로 쿼리 날리기

# from flask import Flask, render_template, request

# app = Flask(__name__)

# @app.route('/welcome')
# def get_welcome():
#     user_name = request.args.get('user_name')
#     return render_template('result.html', name=user_name)

# if __name__ == '__main__':
#     app.run(host='0.0.0.0', port=31337)



#3번 방식       <form> 태그를 통한 POST 데이터 입력 처리

# 로그인 화면 구현

from flask import Flask, render_template, request

app = Flask(__name__)


# Simple user data
users = {
    'admin': 'password123',
    'user': 'mypassword'
}


@app.route('/')
def get_index():
    return render_template('login.html')


@app.route('/login', methods=['POST'])
def post_login():
    # Data submitted via <form> tag and POST method
    username = request.form.get('username')
    password = request.form.get('password')

    # Verify username and password
    if username in users and users[username] == password:
        return render_template('success.html', username=username)
    else:
        return render_template('failure.html')


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=31337)