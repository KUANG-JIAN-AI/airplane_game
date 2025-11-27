pip install flask  
pip install flask-sqlalchemy pymysql  

CREATE TABLE `games` (
  `id` int(10) unsigned NOT NULL AUTO_INCREMENT,
  `nickname` varchar(50) NOT NULL DEFAULT '',
  `game_time` int(10) unsigned NOT NULL DEFAULT 0 COMMENT '游戏时长',
  `game_score` int(10) unsigned NOT NULL DEFAULT 0 COMMENT '游戏得分',
  `created_at` datetime NOT NULL,
  `updated_at` datetime NOT NULL,
  `deleted_at` datetime DEFAULT NULL,
  PRIMARY KEY (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;