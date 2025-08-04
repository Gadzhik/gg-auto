import requests
import json


def all_posts():
    #response = requests.request('GET', 'https://jsonplaceholder.typicode.com/posts')
    response = requests.get('https://jsonplaceholder.typicode.com/posts').json()
    assert len(response) == 100, 'Not all post returned'

all_posts()


def one_post():
    post_id = new_post()
    response = requests.get(f'https://jsonplaceholder.typicode.com/posts/{post_id}').json()
    assert response['id'] == post_id

one_post()


def new_post():
    body = {
        "title": "new title",
        "body": "new body",
        "userId": 1
    }
    headers = {
        "Content-Type": "application/json"
    }
    response = requests.post('https://jsonplaceholder.typicode.com/posts', json=body, headers=headers)
    return response.json()['id']

new_post()


def post_request():
    # данные которые мы передадим в data= и headers =
    # body - это словарь и запросы не умеют с ним работать. Чтобы возможно было с ним работать мы преобразуем его в json. Для этого вызовем метод dumps и передадим ему словарь (это как один из вариантов)
    # body = json.dumps({
    #     "title": "test title",
    #     "body": "test body",
    #     "userId": 1
    # })


    body = {
        "title": "test title",
        "body": "test body",
        "userId": 1
    }
    headers = {
        "Content-Type": "application/json"
    }
    # второй вариант - вместо data сразу подставить json и тогда сразу будут отправляться данные в виде json (было - data=body, стало json=body)
    response = requests.post('https://jsonplaceholder.typicode.com/posts', json=body, headers=headers)
    assert response.status_code == 201, 'Status code is incorrect'
    assert response.json()['id'] == 101, 'Id is incorrect'

post_request()

# удаляем добавленый пост
def clear(post_id):
    response = requests.delete(f'https://jsonplaceholder.typicode.com/posts/{post_id}')


def put_request():
    # получаем ИД созданного поста из предыдущей функции и подставляем его ниже в запрос
    post_id = new_post()

    body = {
        "title": "test title-put-req",
        "body": "test body for put",
        "userId": 1
    }
    headers = {
        "Content-Type": "application/json"
    }
    response = requests.put(f'https://jsonplaceholder.typicode.com/posts/{post_id}', json=body, headers=headers).json()
    assert response['title'] == 'test title-put-req'
    clear(post_id)

put_request()


def patch_request():
    post_id = new_post()
    body = {
        "body": "test body for patch",
        "userId": 3
    }
    headers = {
        "Content-Type": "application/json"
    }
    response = requests.patch(f'https://jsonplaceholder.typicode.com/posts/{post_id}', json=body, headers=headers).json()
    print(response)
    clear(post_id)

patch_request()


def delete_request():
    post_id = new_post()
    response = requests.delete(f'https://jsonplaceholder.typicode.com/posts/{post_id}')
    print(response.json())

delete_request()
