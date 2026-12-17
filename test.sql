INSERT INTO `TeleUsers` (`telegram_id`, `name`) VALUES
    (1001, 'Alex Morgan'),
    (1002, 'Jamie Chen'),
    (1003, 'Sam Rivera'),
    (1004, 'Taylor Kim'),
    (1005, 'Morgan Lee'),
    (1006, 'Jordan Patel');

INSERT INTO `Events` (`id`, `name`, `organisers`, `location`, `set_duration_minutes`, `start_time`, `end_time`, `is_paid`) VALUES
    (1, 'Summer Jam Night', 'Alex Morgan; Taylor Kim', 'The Blue Room', 45, '2025-08-16 18:00:00', '2025-08-16 23:00:00', 1),
    (2, 'Riverside Acoustic Evening', 'Jamie Chen', 'Riverside Cafe', 30, '2025-08-23 17:30:00', '2025-08-23 21:30:00', 0),
    (3, 'Garage Sessions', 'Sam Rivera; Morgan Lee', 'Warehouse Studio', 40, '2025-09-06 19:00:00', '2025-09-07 00:30:00', 1);

INSERT INTO `Members` (`id`, `name`, `main_role`, `is_current`) VALUES
    (1, 'Casey Adams', 1, 1),
    (2, 'Riley Brooks', 2, 1),
    (3, 'Drew Carter', 3, 1),
    (4, 'Parker Davis', 4, 1),
    (5, 'Quinn Evans', 5, 1),
    (6, 'Rowan Foster', 6, 1),
    (7, 'Skyler Green', 7, 1),
    (8, 'Finley Hughes', 1, 1),
    (9, 'Reese Irving', 2, 0),
    (10, 'Dakota Jones', 5, 1);

INSERT INTO `Bands` (`id`, `event_id`, `band_name`) VALUES
    (1, 1, 'Midnight Echo'),
    (2, 1, 'Velvet Current'),
    (3, 2, 'Sunday Strings'),
    (4, 3, 'Static Avenue');

INSERT INTO `BandMembers` (`id`, `band_id`, `member_id`, `main_role`) VALUES
    (1, 1, 1, 1),
    (2, 1, 2, 2),
    (3, 1, 3, 3),
    (4, 1, 5, 5),
    (5, 2, 8, 1),
    (6, 2, 2, 2),
    (7, 2, 4, 4),
    (8, 2, 10, 5),
    (9, 3, 7, 7),
    (10, 3, 6, 6),
    (11, 3, 1, 1),
    (12, 4, 8, 1),
    (13, 4, 9, 2),
    (14, 4, 3, 3),
    (15, 4, 4, 4);

INSERT INTO `Bookings` (`id`, `band_id`, `name_of_user`, `start_time`, `end_time`, `is_deleted`, `telegram_id`) VALUES
    (1, 1, 'Alex Morgan', '2025-08-16 19:00:00', '2025-08-16 19:45:00', 0, 1001),
    (2, 2, 'Taylor Kim', '2025-08-16 20:15:00', '2025-08-16 21:00:00', 0, 1004),
    (3, NULL, 'Morgan Lee', '2025-08-16 22:00:00', '2025-08-16 22:30:00', 1, 1005),
    (4, 3, 'Jamie Chen', '2025-08-23 18:00:00', '2025-08-23 18:30:00', 0, 1002),
    (5, 4, 'Sam Rivera', '2025-09-06 20:00:00', '2025-09-06 20:40:00', 0, 1003),
    (6, 4, 'Jordan Patel', '2025-09-06 21:30:00', '2025-09-06 22:10:00', 0, 1006);

INSERT INTO `Admin` (`id`, `name`, `password`) VALUES
    (1, 'admin', 'change-me'),
    (2, 'event_manager', 'change-me');
