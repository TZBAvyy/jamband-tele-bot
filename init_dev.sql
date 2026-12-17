DROP TABLE IF EXISTS `Admin`;
DROP TABLE IF EXISTS `Bookings`;
DROP TABLE IF EXISTS `BandMembers`;
DROP TABLE IF EXISTS `Members`;
DROP TABLE IF EXISTS `Bands`;
DROP TABLE IF EXISTS `Events`;
DROP TABLE IF EXISTS `Roles`;
DROP TABLE IF EXISTS `TeleUsers`;

CREATE TABLE IF NOT EXISTS `TeleUsers`(
    `telegram_id` INTEGER PRIMARY KEY,
    `name` TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS `Roles`(
    `id` INTEGER PRIMARY KEY,
    `name` TEXT UNIQUE NOT NULL,
    UNIQUE (`name`)
);
CREATE TABLE IF NOT EXISTS `Events`(
    `id` INTEGER PRIMARY KEY,
    `name` TEXT NOT NULL,
    `organisers` TEXT NOT NULL,
    `location` TEXT NOT NULL,
    `set_duration_minutes` INT UNSIGNED NOT NULL DEFAULT 30,
    `start_time` DATETIME NOT NULL,
    `end_time` DATETIME NULL,
    `is_paid` BOOLEAN NOT NULL DEFAULT 0
);
CREATE TABLE IF NOT EXISTS `Members`(
    `id` INTEGER PRIMARY KEY,
    `name` TEXT NOT NULL,
    `main_role` INTEGER NOT NULL,
    `is_current` BOOLEAN NOT NULL,
    FOREIGN KEY(`main_role`) REFERENCES `Roles`(`id`)
);
CREATE TABLE IF NOT EXISTS `Bands`(
    `id` INTEGER PRIMARY KEY,
    `event_id` INTEGER,
    `band_name` TEXT NOT NULL,
    FOREIGN KEY(`event_id`) REFERENCES `Events`(`id`)
);
CREATE TABLE IF NOT EXISTS `BandMembers`(
    `id` INTEGER PRIMARY KEY,
    `band_id` INTEGER NOT NULL,
    `member_id` INTEGER NOT NULL,
    `main_role` INTEGER NOT NULL,
    FOREIGN KEY(`band_id`) REFERENCES `Bands`(`id`),
    FOREIGN KEY(`member_id`) REFERENCES `Members`(`id`),
    FOREIGN KEY(`main_role`) REFERENCES `Roles`(`id`)
);

CREATE TABLE IF NOT EXISTS `Bookings`(
    `id` INTEGER PRIMARY KEY,
    `band_id` INTEGER DEFAULT NULL,
    `name_of_user` TEXT NOT NULL,
    `start_time` DATETIME NOT NULL,
    `end_time` DATETIME NOT NULL,
    `is_deleted` BOOLEAN NOT NULL DEFAULT 0,
    `telegram_id` INTEGER NOT NULL,
    FOREIGN KEY(`band_id`) REFERENCES `Bands`(`id`),
    FOREIGN KEY(`telegram_id`) REFERENCES `TeleUsers`(`telegram_id`)
);
CREATE TABLE IF NOT EXISTS `Admin`(
    `id` INTEGER PRIMARY KEY,
    `name` VARCHAR(255) NOT NULL,
    `password` VARCHAR(255) NOT NULL
);

INSERT INTO `Roles` (`name`) VALUES
    ('Guitar'),
    ('Bass'),
    ('Drums'),
    ('Keys'),
    ('Vocals'),
    ('Winds'),
    ('Other')
ON CONFLICT(`name`) DO NOTHING;