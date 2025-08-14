from flask import Flask, render_template, request, redirect, url_for, session, jsonify,flash, send_from_directory
from werkzeug.utils import secure_filename
import os


app = Flask(__name__)
app.secret_key = "super secret key"




@app.route('/properties')
def properties():
    return render_template('properties.html')


@app.route('/properties-details')
def property_details():
    return render_template('property_details.html')


@app.route('/contact')
def contact():
    return render_template('contact.html')

@app.route('/chat')
def chat():
    sid = session['id']
    print(session['id'])
    cursor.execute("SELECT * FROM accounts WHERE id = %s", (sid,))  # Fetch fullname results
    person_info = cursor.fetchone()
    fullname = person_info[2]

    return render_template('Chat.html', fullname=fullname)


@app.route('/chat')
def logChat():
    return render_template('Logged_Chat.html')

@app.route('/owchat')
def owchat():
    sid = session['id']
    print(session['id'])
    cursor.execute("SELECT * FROM accounts WHERE id = %s", (sid,))  # Fetch fullname results
    person_info = cursor.fetchone()
    fullname = person_info[2]

    return render_template('ownerchat.html', fullname=fullname)




# Line 34 to 109 used for user pov
@app.route('/Logged_index', methods=['GET', 'POST'])
def Logged_index():
    sid = session.get('id')

    if sid is None:
        # Handle the case when 'id' is not in the session (redirect to login or handle it as needed)
        return redirect(url_for('Login'))  # Use the correct endpoint name

    print(sid)
    cursor.execute("SELECT * FROM accounts WHERE id = %s", (sid,))
    person_info = cursor.fetchone()

    if person_info:
        fullname = person_info[2]  # Assuming the fullname is in the third column
        return render_template('Logged_index.html', fullname=fullname)
    else:
        # Handle the case when the user with the given 'id' is not found in the database
        return redirect(url_for('Login'))  # Use the correct endpoint name


@app.route('/Logged_Apartment')
def Logged_Appartt():
    sid = session['id']
    print(session['id'])
    cursor.execute("SELECT * FROM accounts WHERE id = %s", (sid,))  # Fetch fullname results
    person_info = cursor.fetchone()
    fullname = person_info[2]
    return render_template('Logged_Apartment.html', fullname=fullname)


@app.route('/Logged_ApartDetails')
def apart_dts():
    sid = session['id']
    print(session['id'])
    cursor.execute("SELECT * FROM accounts WHERE id = %s", (sid,))  # Fetch fullname results
    person_info = cursor.fetchone()
    fullname = person_info[2]
    return render_template('Logged_ApartDetails.html', fullname=fullname)


@app.route('/Logged_Contact')
def contcz():
    sid = session['id']
    print(session['id'])
    cursor.execute("SELECT * FROM accounts WHERE id = %s", (sid,))  # Fetch fullname results
    person_info = cursor.fetchone()
    fullname = person_info[2]
    return render_template('Logged_Contact.html', fullname=fullname)

@app.route('/profile', methods=['GET', 'POST'])
def profile():
    sid = session.get('id')
    if not sid:
        # Handle case where user is not logged in
        return redirect(url_for('login'))

    select_query = "SELECT * FROM accounts WHERE id=%s"
    cursor.execute(select_query, (sid,))
    person_info = cursor.fetchone()

    if person_info:
        session['loggedin'] = True

        if request.method == 'POST':
            fullname = request.form['fullname']
            email = request.form['email']
            password = request.form['password']
            contact = request.form['contact']

            # Check if 'profile_picture' is in request.files
            if 'validID' in request.files:
                image = request.files['validID']

                if image:
                    try:
                        # Save the image with a secure filename
                        filename = secure_filename(image.filename)
                        image.save('static/images/' + filename)  # Save the image to the server directory

                        # Update the database with the file path
                        update_query = "UPDATE accounts SET fullname=%s, email=%s, password=%s, contact=%s, validID=%s WHERE id=%s"
                        cursor.execute(update_query, (fullname, email, password, contact, filename, sid))
                        connection.commit()

                        # Fetch updated user information
                        cursor.execute("SELECT * FROM accounts WHERE id = %s", (sid,))
                        person_info = cursor.fetchone()

                        flash('Profile updated successfully!', 'success')
                        return redirect(url_for('profile'))

                    except Exception as e:
                        print('Error saving image:', e)
                        flash('Error saving image. Please try again.', 'error')
                        return redirect(url_for('profile'))

            # Update the database without changing the profile picture
            update_query = "UPDATE accounts SET fullname=%s, email=%s, password=%s, contact=%s WHERE id=%s"
            cursor.execute(update_query, (fullname, email, password, contact, sid))
            connection.commit()

            flash('Profile updated successfully!', 'success')
            return redirect(url_for('profile'))

    return render_template('profile.html', fullname=person_info[2], contact=person_info[5], email=person_info[3], password=person_info[4], validID=person_info[7])


# Line 112 to 188 used for user pov
@app.route('/owner_index', methods=['GET', 'POST'])
def owner_index():
    sid = session.get('id')

    if sid is None:
        # Handle the case when 'id' is not in the session (redirect to login or handle it as needed)
        return redirect(url_for('Login'))  # Use the correct endpoint name

    print(sid)
    cursor.execute("SELECT * FROM accounts WHERE id = %s", (sid,))
    person_info = cursor.fetchone()

    if person_info:
        fullname = person_info[2]  # Assuming the fullname is in the third column
        return render_template('owner_index.html', fullname=fullname)
    else:
        # Handle the case when the user with the given 'id' is not found in the database
        return redirect(url_for('Login'))  # Use the correct endpoint name



@app.route('/owner_apartment', methods=['GET', 'POST'])
def owner_apart():
    sid = session.get('id')
    cursor.execute("SELECT * FROM accounts WHERE id = %s", (sid,))
    person_info = cursor.fetchone()
    fullname = person_info[2]
    connection.commit()
    if request.method == 'POST':
        apart_name = request.form.get('apart_name', default=None)
        apart_loc = request.form.get('apart_loc', default=None)
        apart_slot = request.form.get('apart_slot', default=None)
        apart_area = request.form.get('apart_area', default=None)
        apart_bedroom = request.form.get('apart_bedroom', default=None)
        apart_bathroom = request.form.get('apart_bathroom', default=None)

        # Store apartment information in the session
        session['apart_name'] = apart_name
        session['apart_loc'] = apart_loc
        session['apart_slot'] = apart_slot
        session['apart_area'] = apart_area
        session['apart_bedroom'] = apart_bedroom
        session['apart_bathroom'] = apart_bathroom

    # Render the template with the session variables
    return render_template('owner_apartment.html', fullname=fullname,
                           apart_name=session.get('apart_name', default=None),
                           apart_loc=session.get('apart_loc', default=None),
                           apart_bedroom=session.get('apart_bedroom', default=None),
                           apart_bathroom=session.get('apart_bathroom', default=None),
                           apart_area=session.get('apart_area', default=None),
                           apart_slot=session.get('apart_slot', default=None))


@app.route('/owner_apartmentDetails', methods=['GET', 'POST'])
def owner_apartdts():
    sid = session['id']
    cursor.execute("SELECT * FROM accounts WHERE id = %s", (sid,))
    person_info = cursor.fetchone()
    fullname = person_info[2]
    acc_id = person_info[0]


    if request.method == 'POST':
        # Get form data
        apart_name = request.form['apart_name']
        apart_loc = request.form['apart_loc']
        apart_slot = request.form['apart_slot']
        apart_area = request.form['apart_area']
        apart_bedroom = request.form['apart_bedroom']
        apart_bathroom = request.form['apart_bathroom']

        # Handling file upload - Save the file and get the filename
        image = request.files['apart_img']
        if image:
            try:
                image.save('static/assets/images/' + secure_filename(image.filename))
                filename = image.filename
            except Exception as e:
                print('Error saving image:', e)
                filename = None
        else:
            filename = None

        try:
            insert_query = "INSERT INTO apartment (apart_name, apart_loc, apart_slot, apart_area, apart_bedroom, apart_bathroom, apart_img, id) VALUES (%s, %s, %s, %s, %s, %s, %s, %s)"
            cursor.execute(insert_query,(apart_name, apart_loc, apart_slot, apart_area, apart_bedroom, apart_bathroom, filename, acc_id))
            connection.commit()
            print("Apartment details inserted successfully")
            response = {'success': True, 'message': 'Registration successful.'}  # Set response to 'success' upon successful insertion
            return jsonify(response)
            return redirect(url_for('owner_apartdts'))  # Redirect to the same page after successful insertion

            # Set a flag to indicate successful submission
            submitted = True

            # Fetch dog and cat lists from the database
            image_query = "SELECT * FROM apartment"

            cursor.execute(image_query)
            showimg = cursor.fetchall()

        except mysql.connector.Error as e:
            print(f"Error inserting apartment details: {e}")
            connection.rollback()
            return render_template('owner_apartmentDetails.html', fullname=fullname, text='Error inserting apartment details')

    return render_template('owner_apartmentDetails.html', fullname=fullname)




@app.route('/owner_contact')
def owner_contact():
    sid = session['id']
    print(session['id'])
    cursor.execute("SELECT * FROM accounts WHERE id = %s", (sid,))  # Fetch fullname results
    person_info = cursor.fetchone()
    fullname = person_info[2]
    return render_template('owner_contact.html', fullname=fullname)


@app.route('/create_container', methods=['POST'])
def create_container():
    sid = session.get('id')
    fullname = None

    if sid:
        cursor.execute("SELECT * FROM accounts WHERE id = %s", (sid,))
        person_info = cursor.fetchone()

        if person_info:
            fullname = person_info[2]

    return render_template('owner_apartment.html', fullname=fullname)



@app.route('/owner_profile', methods=['GET', 'POST'])
def owner_profile():
    sid = session.get('id')
    if not sid:
        # Handle case where user is not logged in
        return redirect(url_for('login'))

    select_query = "SELECT * FROM accounts WHERE id=%s"
    cursor.execute(select_query, (sid,))
    person_info = cursor.fetchone()

    if person_info:
        session['loggedin'] = True

        if request.method == 'POST':
            fullname = request.form['fullname']
            email = request.form['email']
            password = request.form['password']
            contact = request.form['contact']

            # Check if 'profile_picture' is in request.files
            if 'validID' in request.files:
                image = request.files['validID']

                if image:
                    try:
                        # Save the image with a secure filename
                        filename = secure_filename(image.filename)
                        image.save('static/images/' + filename)  # Save the image to the server directory

                        # Update the database with the file path
                        update_query = "UPDATE accounts SET fullname=%s, email=%s, password=%s, contact=%s, validID=%s WHERE id=%s"
                        cursor.execute(update_query, (fullname, email, password, contact, filename, sid))
                        connection.commit()

                        # Fetch updated user information
                        cursor.execute("SELECT * FROM accounts WHERE id = %s", (sid,))
                        person_info = cursor.fetchone()

                        flash('Profile updated successfully!', 'success')
                        return redirect(url_for('owner_profile'))

                    except Exception as e:
                        print('Error saving image:', e)
                        flash('Error saving image. Please try again.', 'error')
                        return redirect(url_for('owner_profile'))

            # Update the database without changing the profile picture
            update_query = "UPDATE accounts SET fullname=%s, email=%s, password=%s, contact=%s WHERE id=%s"
            cursor.execute(update_query, (fullname, email, password, contact, sid))
            connection.commit()

            flash('Profile updated successfully!', 'success')
            return redirect(url_for('owner_profile'))

    return render_template('owner_profile.html', fullname=person_info[2], contact=person_info[5], email=person_info[3],
                           password=person_info[4], validID=person_info[7])


from flask import render_template, request

# ... (existing code)




@app.route('/adminlogin', methods=['GET','POST'])
def adminlogin():

    if request.method == 'POST' and 'email' in request.form and 'password' in request.form:
        password = request.form['password']
        email = request.form['email']

        cursor.execute("SELECT * FROM admin WHERE email = %s AND password = %s", (email, password))
        user = cursor.fetchone()

        if user:

            session['loggedin'] = True
            session['id'] = user[0]
            session['email'] = user[1]
            session['fullname'] = user[2]

            return redirect(url_for('admin'))

        else:
            flash('Incorrect email/password!', 'error')

    return render_template('adminlogin.html')

@app.route('/admin')
def admin():
    sid = session.get('id')

    if sid is None:
        # Handle the case when 'id' is not in the session (redirect to login or handle it as needed)
        return redirect(url_for('adminlogin'))  # Use the correct endpoint name

    print(sid)

    try:
        cursor.execute("SELECT id, acc_type, firstname, middlename, lastname, suffix, email, contact, status, validID FROM accounts")
        accounts_data = cursor.fetchall()
        accounts_columns = ['ID', 'Account Type', 'First Name', 'Middle Name', 'Last Name', 'Suffix', 'Email','Contact', 'Status', 'validID']
        return render_template('admin.html', accounts_columns=accounts_columns, accounts_data=accounts_data)
    except mysql.connector.Error as e:
        print(f"Error fetching data from the database {e}:")
        return render_template('admin.html', accounts_columns=[], accounts_data=[])

@app.route('/update_status/<int:user_id>', methods=['POST'])
def update_status(user_id):
    try:
        new_status = request.form.get('status')
        cursor.execute("UPDATE accounts SET status = %s WHERE id = %s", (new_status, user_id))
        connection.commit()
        return redirect(url_for('admin'))
    except mysql.connector.Error as e:
        print(f"Error updating status: {e}")
        connection.rollback()
        return redirect(url_for('admin'))

from flask import jsonify, redirect, url_for
from flask import jsonify, request, session, render_template

static_users = {
    'tenant@example.com': {
        'password': 'tenant123',
        'id': 1,
        'acc_type': 'tenant',
        'fullname': 'John Tenant',
        'status': 'approved'
    },
    'owner@example.com': {
        'password': 'owner123',
        'id': 2,
        'acc_type': 'owner',
        'fullname': 'Jane Owner',
        'status': 'approved'
    },
    'pending@example.com': {
        'password': 'pending123',
        'id': 3,
        'acc_type': 'tenant',
        'fullname': 'Pending User',
        'status': 'pending'
    },
    'declined@example.com': {
        'password': 'declined123',
        'id': 4,
        'acc_type': 'tenant',
        'fullname': 'Declined User',
        'status': 'declined'
    }
}
@app.route('/Login', methods=['GET', 'POST'])
def Login():
    if request.method == 'POST':
        email = request.form.get('email')
        password = request.form.get('password')

        if email in static_users and static_users[email]['password'] == password:
            user = static_users[email]
            session['loggedin'] = True
            session['id'] = user['id']
            session['acc_type'] = user['acc_type']
            session['email'] = email
            session['fullname'] = user['fullname']

            # Handle account status
            if user['status'] == 'pending':
                return jsonify({'success': 'pending', 'message': 'Your account is still pending approval.'})
            elif user['status'] == 'declined':
                return jsonify({'success': 'declined', 'message': 'Your account has been declined.'})

            # Successful login
            if user['acc_type'] == 'tenant':
                return jsonify({'success': 'tenant', 'message': 'Login successful.'})
            elif user['acc_type'] == 'owner':
                return jsonify({'success': 'owner', 'message': 'Login successful.'})
        else:
            return jsonify({'success': False, 'message': 'Incorrect email or password.'}), 401

    return render_template('Login.html')


@app.route('/register', methods=['GET', 'POST'])
def Reg():
    print("Inside /register route")

    text = ''
    response = {'success': False, 'message': ''}  # Initialize response

    if request.method == 'POST' and all(key in request.form for key in ['acc_type', 'firstname', 'middlename', 'lastname', 'suffix', 'email', 'password', 'contact']):
        acc_type = request.form.get('acc_type')
        firstname = request.form['firstname']
        middlename = request.form['middlename']
        lastname = request.form['lastname']
        suffix = request.form['suffix']
        email = request.form['email']
        password = request.form['password']
        contact = request.form['contact']
        image = request.files['validID']

        status = 'pending'

        print(
            f"Received data: acc_type={acc_type}, fullname={firstname}, middlename={middlename}, lastname={lastname}, suffixname={suffix},email={email}, password={password}, contact={contact}, status={status}, validID={image}")

        cursor.execute("SELECT * FROM accounts WHERE email = %s", (email,))
        accounts = cursor.fetchall()

        if accounts:
            text = "Account already exists"
            response = {'success': False, 'message': 'Registration Failed.'}
        else:
            if image:
                try:
                    image.save('static/images/' + secure_filename(image.filename))
                    image_filename = image.filename
                except Exception as e:
                    print('Error saving image:', e)
                    image_filename = None
            else:
                image_filename = None

            cursor.execute(
                "INSERT INTO accounts (acc_type, firstname, middlename, lastname, suffix, email, password, contact, status, validID) VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s)",
                (acc_type, firstname, middlename, lastname, suffix, email, password, contact, status, image_filename))
            connection.commit()

            print("Account successfully created!")
            response = {'success': True, 'message': 'Registration successful.'}

            return jsonify(response)

    elif request.method == 'POST':
        text = "Fill in the forms"
        response = {'success': False, 'message': 'Registration Failed.'}

    return render_template('Reg.html', text=text, response=response)
@app.route('/get_data', methods=['GET'])
def get_data():
    try:
        # Get filter parameters from request
        min_bedroom = request.args.get('min_bedroom', type=int)
        min_bathroom = request.args.get('min_bathroom', type=int)
        min_slots = request.args.get('min_slots', type=int)

        # Open a new cursor
        cursor = connection.cursor()

        # Build and execute the SQL query with filters
        query = "SELECT * FROM apartment WHERE 1=1"

        if min_bedroom:
            query += f" AND apart_bedroom = {min_bedroom}"

        if min_bathroom:
            query += f" AND apart_bathroom = {min_bathroom}"

        if min_slots:
            query += f" AND apart_slot >= {min_slots}"

        # Order the result by apart_slot in ascending order
        query += " ORDER BY apart_slot ASC"

        cursor.execute(query)
        rows = cursor.fetchall()

        # Process the result
        data = [
            {
                'apart_id': row[0],
                'apart_name': row[1],
                'apart_loc': row[2],
                'apart_slot': row[3],
                'apart_area': row[4],
                'apart_bedroom': row[5],
                'apart_bathroom': row[6],
                'apart_img': row[7]
            }
            for row in rows
        ]

        # Close the cursor
        cursor.close()

        return jsonify(data)

    except Exception as e:
        print(f"Error fetching filtered data: {e}")
        return jsonify({"error": "Failed to fetch data"}), 500

@app.route('/my_data')
def my_data():
    sid = session['id']
    cursor.execute("SELECT * FROM accounts WHERE id = %s", (sid,))
    person_info = cursor.fetchone()
    acc_id = person_info[0]

    cursor.execute("SELECT * FROM apartment WHERE id = %s", (acc_id,))
    rows = cursor.fetchall()

    data = [
        {
         'apart_id': row[0],
         'apart_name': row[1],
         'apart_loc': row[2],
         'apart_slot': row[3],
         'apart_area': row[4],
         'apart_bedroom': row[5],
         'apart_bathroom': row[6],
         'apart_img': row[7]
        }
        for row in rows
    ]
    return jsonify(data)

# Route to update an apartment by ID
@app.route('/update_apartment/<int:apart_id>', methods=['POST'])
def update_apartment(apart_id):

    if request.method == 'POST':
        apart_bedroom = request.json.get('apart_bedroom')
        apart_bathroom = request.json.get('apart_bathroom')
        apart_area = request.json.get('apart_area')
        apart_slot = request.json.get('apart_slot')

        if None in (apart_bedroom, apart_bathroom, apart_area, apart_slot):
            return 'Missing data', 400  # Return a 400 error if any data is missing

        try:
            update_query = """
                UPDATE apartment
                SET apart_bedroom = %s, apart_bathroom = %s, apart_area = %s, apart_slot = %s
                WHERE apart_id = %s
                """
            cursor.execute(update_query, (apart_bedroom, apart_bathroom, apart_area, apart_slot, apart_id))
            connection.commit()
            return 'Apartment details updated successfully'
        except Exception as e:
            print(f"Error updating apartment: {e}")
            return 'Error updating apartment', 500  # Return a 500 error for any server-side issues

@app.route('/delete_apartment/<int:apart_id>', methods=['DELETE'])
def delete_apartment_route(apart_id):
    if request.method == 'DELETE':
        result = delete_apartment(apart_id)
        return result


def delete_apartment(apart_id):
    try:
        print(f"Received DELETE request for ID: {apart_id}")

        # Implement the logic to delete the apartment with the given ID from the database
        delete_query = "DELETE FROM apartment WHERE apart_id = %s"
        cursor.execute(delete_query, (apart_id,))
        connection.commit()

        # Check if any rows were affected
        if cursor.rowcount == 0:
            # No rows were affected, meaning the apartment with the given ID does not exist
            return jsonify({'error': 'Apartment not found'}), 404

        # Send a success response
        return jsonify({'message': 'Apartment deleted successfully'})
    except mysql.connector.Error as e:
        # Handle specific MySQL errors
        error_msg = f"Error deleting apartment: {e.msg}"
        print(error_msg)
        connection.rollback()
        return jsonify({'error': error_msg}), 500
    except Exception as e:
        # Handle other unexpected exceptions
        error_msg = f"Unexpected error: {str(e)}"
        print(error_msg)
        connection.rollback()
        return jsonify({'error': error_msg}), 500



def delete_account(user_id):
    if request.method == 'DELETE':
        result = delete_account(user_id)
        return result

    cursor.execute("DELETE FROM accounts WHERE user_id = %s", (user_id,))
    connection.commit()

    flash(f'Account with ID {user_id} has been deleted successfully.', 'success')
    return redirect(url_for('admin_page'))


@app.route('/delete_account/<int:user_id>', methods=['POST'])
def delete_account_route(user_id):
    try:
        cursor.execute("DELETE FROM accounts WHERE id = %s", (user_id,))
        connection.commit()
        flash(f'Account with ID {user_id} has been deleted successfully.', 'success')
        return redirect(url_for('admin'))
    except mysql.connector.Error as e:
        print(f"Error deleting account: {e}")
        connection.rollback()
        flash('An error occurred while deleting the account.', 'error')
        return redirect(url_for('admin'))


@app.route('/logout')
def logout():
    session.pop('loggedin', None)
    session.pop('id', None)
    session.pop('fullname', None)
    session.pop('email', None)
    session.pop('password', None)
    session.pop('contact', None)
    session.pop('status', None)
    return render_template('index.html')

@app.route('/adminlog')
def adminlog():
    session.pop('loggedin', None)
    session.pop('id', None)
    session.pop('email', None)
    session.pop('password', None)
    return render_template('adminlogin.html')

@app.route('/')
def index():
    return render_template('index.html')


@app.route('/submit', methods=['POST'])
def submit():
    if request.method == 'POST':
        image = request.files('image')

        # Handling file upload - Save the file and get the filename
        image = request.files['image']
        if image:
            try:
                image.save('static/images/' + secure_filename(image.filename))
                image_filename = image.filename
            except Exception as e:
                print('Error saving image:', e)
                image_filename = None
        else:
            image_filename = None

        # Insert pet details into the database based on category (dog or cat)
        insert_query = "INSERT INTO images (image) VALUES (%s)"
        cursor.execute(insert_query, (image_filename,))
        connection.commit()

        # Set a flag to indicate successful submission
        submitted = True

        # Fetch dog and cat lists from the database
        image_query = "SELECT * FROM images WHERE acc_type IN ('tenant', 'owner')"

        cursor.execute(image_query)
        showimg = cursor.fetchall()

        # Testing if JavaScript function executes after form submission
        return jsonify({'message': 'Form submitted successfully'})

        return render_template('profile.html', showimg=showimg, submitted=submitted)

@app.route('/img')
def img():
    # Fetch dog and cat lists from the database
    image_query = "SELECT * FROM images WHERE acc_type IN ('tenant', 'owner')"

    cursor.execute(image_query)
    showimg = cursor.fetchall()
    return render_template('profile.html', showimg=showimg)


if __name__ == '__main__':
    app.run(debug=True)


@app.teardown_appcontext
def close_connection(exception):
    if 'connection' in locals():
        connection.close()
        print("Connection closed")
