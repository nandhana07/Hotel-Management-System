
from flask import Flask, render_template, request, redirect, url_for, flash
from database import get_connection
from datetime import date
import os 

#import sqlite3
#con=sqlite3.connect('BookingDB.db' , check_same_thread=False)

app = Flask(__name__)
app.secret_key = "mysecretkey"

#@app.route("/")
@app.route("/booking")
def home():
    return render_template("booking.html")



@app.route("/save_booking", methods=["POST"]) 
def save_booking():

    guest_name = request.form["guest_name"]
    phone = request.form["phone"]
    email = request.form["email"]
    room_type = request.form["room_type"]
    checkin = request.form["checkin"]
    checkout = request.form["checkout"]
    adults = request.form["adults"]
    children = request.form["children"]
    nationality = request.form["nationality"]
    address = request.form["address"]
    gender = request.form["gender"]
    dob = request.form["dob"]
    id_type = request.form["id_type"]
    id_number = request.form["id_number"]
    special_request = request.form["special_request"]

    if checkin < str(date.today()):
        flash("Check-In Date cannot be in the past!")
        return redirect(url_for("home"))

    if checkout <= checkin:
       flash("Check-Out Date must be later than Check-In Date!")
       return redirect(url_for("home"))


    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
    """
    INSERT INTO Bookings
    (
        GuestName,
        Phone,
        Email,
        Nationality,
        Address,
        Gender,
        DateOfBirth,
        IDProofType,
        IDProofNumber,
        CheckInDate,
        CheckOutDate,
        RoomType,
        Adults,
        Children,
        SpecialRequest
    )
    VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
    """,
    (
        guest_name,
        phone,
        email,
        nationality,
        address,
        gender,
        dob,
        id_type,
        id_number,
        checkin,
        checkout,
        room_type,
        adults,
        children,
        special_request
    )
)

    conn.commit()

    cursor.close()
    conn.close()

    flash("Booking Saved Successfully!")
    return redirect(url_for("home"))

@app.route("/update_booking/<int:booking_id>", methods=["POST"])
def update_booking(booking_id):

    guest_name = request.form["guest_name"]
    phone = request.form["phone"]
    email = request.form["email"]
    room_type = request.form["room_type"]
    checkin = request.form["checkin"]
    checkout = request.form["checkout"]
    adults = request.form["adults"]
    children = request.form["children"]
    nationality = request.form["nationality"]
    address = request.form["address"]
    gender = request.form["gender"]
    dob = request.form["dob"]
    id_type = request.form["id_type"]
    id_number = request.form["id_number"]
    special_request = request.form["special_request"]

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        UPDATE Bookings
        SET
            GuestName=?,
            Phone=?,
            Email=?,
            Nationality=?,
            Address=?,
            Gender=?,
            DateOfBirth=?,
            IDProofType=?,
            IDProofNumber=?,
            CheckInDate=?,
            CheckOutDate=?,
            RoomType=?,
            Adults=?,
            Children=?,
            SpecialRequest=?
        WHERE BookingID=?
    """,
    (
        guest_name,
        phone,
        email,
        nationality,
        address,
        gender,
        dob,
        id_type,
        id_number,
        checkin,
        checkout,
        room_type,
        adults,
        children,
        special_request,
        booking_id
    ))

    conn.commit()

    cursor.close()
    conn.close()

    # flash("Booking Updated Successfully!")

    # return redirect(url_for("view_bookings"))
    flash("Booking Updated Successfully!")
    return redirect(url_for("edit_booking", booking_id=booking_id))


@app.route("/view_bookings")
def view_bookings():

    from_date = request.args.get("from_date", "")
    to_date = request.args.get("to_date", "")
    guest_name = request.args.get("guest_name", "")
    room_type = request.args.get("room_type", "")

    page = request.args.get("page", 1, type=int)
    per_page = 50
    offset = (page - 1) * per_page

    conn = get_connection()
    cursor = conn.cursor()

    query = """
    SELECT *
    FROM Bookings
    WHERE 1=1
    """

    count_query = """
    SELECT COUNT(*)
    FROM Bookings
    WHERE 1=1
    """

    params = []

    if guest_name:
        query += " AND GuestName LIKE ?"
        count_query += " AND GuestName LIKE ?"
        params.append("%" + guest_name + "%")

    if room_type:
        query += " AND RoomType=?"
        count_query += " AND RoomType=?"
        params.append(room_type)

    if from_date:
        query += " AND CheckInDate>=?"
        count_query += " AND CheckInDate>=?"
        params.append(from_date)

    if to_date:
        query += " AND CheckInDate<=?"
        count_query += " AND CheckInDate<=?"
        params.append(to_date)

    cursor.execute(count_query, params)
    total_records = cursor.fetchone()[0]

    total_pages = (total_records + per_page - 1) // per_page

    query += """
    ORDER BY BookingID DESC
    OFFSET ? ROWS
    FETCH NEXT ? ROWS ONLY
    """

    params2 = params + [offset, per_page]

    cursor.execute(query, params2)

    bookings = cursor.fetchall()

    cursor.close()
    conn.close()

    return render_template(
        "view_bookings.html",
        bookings=bookings,
        page=page,
        total_pages=total_pages,
        from_date=from_date,
        to_date=to_date,
        guest_name=guest_name,
        room_type=room_type
    )

@app.route("/edit_booking/<int:booking_id>")
def edit_booking(booking_id):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT *
        FROM Bookings
        WHERE BookingID=?
    """, (booking_id,))

    booking = cursor.fetchone()

    cursor.close()
    conn.close()

    return render_template(
        "booking.html",
        booking=booking,
        edit=True
    )

@app.route("/")
def dashboard():
    return render_template("dashboard.html")


if __name__ == "__main__":
    app.run(debug=True)






