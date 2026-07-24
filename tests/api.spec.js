
import { test, expect } from '@playwright/test';

test('Create User API', async ({ request }) => {

    const response = await request.post(
        'https://jsonplaceholder.typicode.com/posts',
        {
            data: {
                title: 'Divyasingh',
                body: 'QA Testing',
                userId: 1
            }
        }
    );

    const body = await response.json();

    console.log(body);

    expect(response.status()).toBe(201);

});

test('Header Validation', async ({ request }) => {

    const response = await request.get(
        'https://jsonplaceholder.typicode.com/users'
    );

    const headers = response.headers();

    console.log(headers);

    expect(headers['content-type'])
        .toContain('application/json');

});

test('Response Time', async ({ request }) => {

    const start = Date.now();

    const response = await request.get(
        'https://jsonplaceholder.typicode.com/users'
    );

    const end = Date.now();

    const responseTime = end - start;

    console.log('Response Time:', responseTime);

    expect(response.status()).toBe(200);

});