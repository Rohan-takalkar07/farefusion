from app import app

with app.test_client() as client:
    # Simulate logged-in user
    with client.session_transaction() as sess:
        sess['user_id'] = 1
        sess['is_admin'] = False
        sess['user_email'] = 'test@example.com'

    data = {
        'source': 'Bengaluru, India',
        'destination': 'Mysore, India',
        'ride_type': 'cab'
    }

    res = client.post('/compare', data=data, follow_redirects=True)
    print('Status code:', res.status_code)
    print('Response length:', len(res.data))
    print(res.data.decode('utf-8')[:1000])
