-- phpMyAdmin SQL Dump
-- version 5.2.1
-- https://www.phpmyadmin.net/
--
-- Host: 127.0.0.1
-- Generation Time: Dec 08, 2023 at 07:14 AM
-- Server version: 10.4.32-MariaDB
-- PHP Version: 8.2.12

SET SQL_MODE = "NO_AUTO_VALUE_ON_ZERO";
START TRANSACTION;
SET time_zone = "+00:00";


/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!40101 SET NAMES utf8mb4 */;

--
-- Database: `casestudy`
--

-- --------------------------------------------------------

--
-- Table structure for table `accounts`
--

CREATE TABLE `accounts` (
  `id` int(11) NOT NULL,
  `acc_type` varchar(10) NOT NULL,
  `firstname` varchar(255) NOT NULL,
  `middlename` varchar(255) NOT NULL,
  `lastname` varchar(255) NOT NULL,
  `suffix` varchar(255) DEFAULT NULL,
  `email` varchar(200) NOT NULL,
  `password` varchar(200) NOT NULL,
  `contact` varchar(11) DEFAULT NULL,
  `status` varchar(255) NOT NULL,
  `validID` varchar(255) DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `accounts`
--

INSERT INTO `accounts` (`id`, `acc_type`, `firstname`, `middlename`, `lastname`, `suffix`, `email`, `password`, `contact`, `status`, `validID`) VALUES
(1, 'tenant', 'Kurt', '', '', '', 'kurt@tenant.com', '12345', '0912454545', 'Registered', NULL),
(2, 'owner', 'shik', '', '', '', 'shiktanga@owner.com', '12345', '12345', 'Registered', 'static/uploads\\gayle23.png'),
(7, 'owner', 'KURT RUSSEL', '', '', '', 'kurt@test.com', '1234', '1234', 'Registered', NULL),
(8, 'tenant', 'kurt1', '', '', '', 'kurt2@test.com', '123', '123', 'Registered', NULL),
(9, 'tenant', 'john', 'bow', 'doe', 'jr.', 'doedoe@gmail', 'password', '09362386458', 'Registered', 'photo_2023-11-25_22-08-20.jpg'),
(10, 'owner', 'sharrie', 'masilang', 'matheo', '', 'sharrie@gmail.com', 'password', '09252685974', 'Registered', 'photo_2023-11-25_22-07-49.jpg'),
(11, 'tenant', 'dsadas', 'dasd', 'asd', '', 'asd@asd.com', 'pass', '09412357465', 'declined', 'photo_2023-11-25_22-07-47_2.jpg'),
(12, 'tenant', 'qwe', 'asd', 'rty', '', 'qwerty@gmail.com', 'password', '09254187314', 'pending', 'photo_6305084429902657481_y.jpg');

-- --------------------------------------------------------

--
-- Table structure for table `admin`
--

CREATE TABLE `admin` (
  `Id` int(10) NOT NULL,
  `email` varchar(255) NOT NULL,
  `password` varchar(255) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `admin`
--

INSERT INTO `admin` (`Id`, `email`, `password`) VALUES
(1, 'admin@admin.com', 'adminpass');

-- --------------------------------------------------------

--
-- Table structure for table `apartment`
--

CREATE TABLE `apartment` (
  `apart_id` int(11) NOT NULL,
  `apart_name` varchar(255) NOT NULL,
  `apart_loc` varchar(255) NOT NULL,
  `apart_slot` int(11) NOT NULL,
  `apart_area` varchar(255) NOT NULL,
  `apart_bedroom` int(11) NOT NULL,
  `apart_bathroom` int(11) NOT NULL,
  `apart_img` varchar(255) NOT NULL,
  `id` int(11) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `apartment`
--

INSERT INTO `apartment` (`apart_id`, `apart_name`, `apart_loc`, `apart_slot`, `apart_area`, `apart_bedroom`, `apart_bathroom`, `apart_img`, `id`) VALUES
(1, 'shik bais', 'gapan', 2, '2.00', 2, 2, '', 2),
(2, 'kurt rizz', 'sumacab', 10, '25.00', 1, 1, '', 2),
(4, 'sheik', 'gapan', 10, '20sqm', 2, 1, 'Screenshot_2023-10-01_125557.png', 10),
(5, 'sheik', 'gapan', 10, '20sqm', 2, 1, 'Screenshot_2023-10-01_125557.png', 10),
(6, 'sharrie', 'crushroha', 20, '25sqm', 3, 2, 'photo_2023-11-25_22-07-49.jpg', 10),
(7, 'kurt', 'marawa', 15, '30sqm', 4, 2, 'Screenshot_2023-09-06_225234.png', 10),
(8, 'kurt', 'marawa', 1, '1', 1, 1, 'Screenshot_2023-09-06_151447.png', 10),
(9, 'leo', 'munoz', 5, '30', 3, 3, 'Screenshot_2023-10-10_141755.png', 10),
(10, 'asdas', 'asdasd', 1, '1', 1, 1, 'Screenshot_2023-10-01_125557.png', 10),
(11, 'sdads', 'asdas', 1, '1', 1, 1, 'Screenshot_2023-09-06_225234.png', 10),
(12, 'kurt', 'sumacab', 5, '10', 1, 1, 'Screenshot_2023-10-01_125557.png', 10),
(13, 'kurt', 'sumacab', 5, '10', 1, 1, 'Screenshot_2023-10-01_125557.png', 10),
(14, 'asdasd', 'asdas', 10, '30', 1, 1, 'photo_6305084429902657484_y.jpg', 10);

--
-- Indexes for dumped tables
--

--
-- Indexes for table `accounts`
--
ALTER TABLE `accounts`
  ADD PRIMARY KEY (`id`);

--
-- Indexes for table `admin`
--
ALTER TABLE `admin`
  ADD PRIMARY KEY (`Id`);

--
-- Indexes for table `apartment`
--
ALTER TABLE `apartment`
  ADD PRIMARY KEY (`apart_id`),
  ADD KEY `id` (`id`);

--
-- AUTO_INCREMENT for dumped tables
--

--
-- AUTO_INCREMENT for table `accounts`
--
ALTER TABLE `accounts`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=13;

--
-- AUTO_INCREMENT for table `apartment`
--
ALTER TABLE `apartment`
  MODIFY `apart_id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=15;
COMMIT;

/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
