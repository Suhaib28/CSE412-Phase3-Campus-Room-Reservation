DROP TABLE IF EXISTS waitlist CASCADE;
DROP TABLE IF EXISTS reservation CASCADE;
DROP TABLE IF EXISTS availability CASCADE;
DROP TABLE IF EXISTS room CASCADE;
DROP TABLE IF EXISTS building CASCADE;
DROP TABLE IF EXISTS app_user CASCADE;

CREATE TABLE app_user (
    user_id INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    email VARCHAR(254) NOT NULL UNIQUE,
    password_hash TEXT NOT NULL,
    role VARCHAR(20) NOT NULL,
    CHECK (role IN ('STUDENT', 'STAFF', 'RESOURCE_OFFICER'))
);

CREATE TABLE building (
    building_id INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    building_name VARCHAR(150) NOT NULL,
    building_code VARCHAR(20) NOT NULL UNIQUE,
    address VARCHAR(255) NOT NULL
);

CREATE TABLE room (
    room_id INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    building_id INTEGER NOT NULL,
    room_number VARCHAR(20) NOT NULL,
    capacity INTEGER NOT NULL CHECK (capacity > 0),
    room_type VARCHAR(50) NOT NULL,
    FOREIGN KEY (building_id) REFERENCES building(building_id),
    UNIQUE (building_id, room_number)
);

CREATE TABLE availability (
    availability_id INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    room_id INTEGER NOT NULL,
    date DATE NOT NULL,
    start_time TIME NOT NULL,
    end_time TIME NOT NULL,
    status VARCHAR(20) NOT NULL DEFAULT 'AVAILABLE',
    FOREIGN KEY (room_id) REFERENCES room(room_id),
    CHECK (start_time < end_time),
    CHECK (status IN ('AVAILABLE', 'RESERVED', 'UNAVAILABLE')),
    UNIQUE (room_id, date, start_time, end_time)
);

CREATE TABLE reservation (
    reservation_id INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    user_id INTEGER NOT NULL,
    availability_id INTEGER NOT NULL,
    reserved_at TIMESTAMP WITH TIME ZONE NOT NULL DEFAULT CURRENT_TIMESTAMP,
    status VARCHAR(20) NOT NULL DEFAULT 'CONFIRMED',
    purpose TEXT,
    FOREIGN KEY (user_id) REFERENCES app_user(user_id),
    FOREIGN KEY (availability_id) REFERENCES availability(availability_id),
    CHECK (status IN ('CONFIRMED', 'CANCELED'))
);

CREATE UNIQUE INDEX one_confirmed_reservation_per_slot
ON reservation (availability_id)
WHERE status = 'CONFIRMED';

CREATE TABLE waitlist (
    waitlist_id INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    user_id INTEGER NOT NULL,
    availability_id INTEGER NOT NULL,
    joined_at TIMESTAMP WITH TIME ZONE NOT NULL DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES app_user(user_id),
    FOREIGN KEY (availability_id) REFERENCES availability(availability_id),
    UNIQUE (user_id, availability_id)
);

CREATE INDEX waitlist_fifo
ON waitlist (availability_id, joined_at, waitlist_id);
