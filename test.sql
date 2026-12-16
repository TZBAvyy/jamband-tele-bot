-- Sample data for all tables except Roles (seeded by init.sql).

INSERT INTO `Members` (`name`, `main_role`, `is_current`) VALUES
	('Alex Rivera', (SELECT `id` FROM `Roles` WHERE `name` = 'Guitar'), TRUE),
	('Sam Chen', (SELECT `id` FROM `Roles` WHERE `name` = 'Bass'), TRUE),
	('Jordan Lee', (SELECT `id` FROM `Roles` WHERE `name` = 'Drums'), TRUE),
	('Taylor Morgan', (SELECT `id` FROM `Roles` WHERE `name` = 'Vocals'), TRUE),
	('Casey Patel', (SELECT `id` FROM `Roles` WHERE `name` = 'Keys'), FALSE);

INSERT INTO `Events` (`name`, `organisers`, `location`, `set_duration_minutes`, `start_time`, `end_time`, `is_paid`) VALUES
	('Summer Jam', 'Alex Rivera, Sam Chen', 'Riverside Park', 30, '2026-07-18 17:00:00', '2026-07-18 22:00:00', TRUE),
	('Open Mic Night', 'Taylor Morgan', 'The Blue Note', 20, '2026-08-02 18:30:00', NULL, FALSE);

INSERT INTO `Bands` (`event_id`, `band_name`) VALUES
	(1, 'The Side Streets'),
	(1, 'Late Set'),
	(2, 'The Weekend Trio');

INSERT INTO `BandMembers` (`band_id`, `member_id`, `main_role`) VALUES
	(1, 1, (SELECT `id` FROM `Roles` WHERE `name` = 'Guitar')),
	(1, 2, (SELECT `id` FROM `Roles` WHERE `name` = 'Bass')),
	(1, 3, (SELECT `id` FROM `Roles` WHERE `name` = 'Drums')),
	(1, 4, (SELECT `id` FROM `Roles` WHERE `name` = 'Vocals')),
	(2, 1, (SELECT `id` FROM `Roles` WHERE `name` = 'Guitar')),
	(2, 5, (SELECT `id` FROM `Roles` WHERE `name` = 'Keys')),
	(3, 2, (SELECT `id` FROM `Roles` WHERE `name` = 'Bass')),
	(3, 3, (SELECT `id` FROM `Roles` WHERE `name` = 'Drums')),
	(3, 4, (SELECT `id` FROM `Roles` WHERE `name` = 'Vocals'));

INSERT INTO `Bookings` (`band_id`, `name_of_booker`, `start_time`, `end_time`, `is_deleted`) VALUES
	(1, 'Morgan Events', '2026-07-18 18:00:00', '2026-07-18 19:00:00', FALSE),
	(3, 'Jamie Smith', '2027-08-02 19:00:00', '2027-08-02 20:00:00', FALSE),
	(NULL, 'Unassigned test booking', '2027-08-10 15:00:00', '2027-08-10 16:00:00', FALSE),
    (NULL, 'Deleted booking test', '2026-09-10 15:00:00', '2026-09-10 16:00:00', TRUE);

INSERT INTO `Admin` (`name`, `password`) VALUES
	('test-admin', 'replace-with-a-test-password');
