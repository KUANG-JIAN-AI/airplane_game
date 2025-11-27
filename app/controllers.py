from flask import jsonify, request

from .models import Games, db


def leaderboard():
    # 查询分数最高前10名玩家
    data = request.get_json()  # 从请求体里解析 JSON
    userid = data.get("userid", 0)
    score = data.get("score", 0)
    # 查找已有玩家
    player = Games.query.filter_by(id=userid).first()
    if player:
        # 更新分数和游戏时间
        player.game_score = score

    db.session.commit()
    players = Games.query.order_by(Games.game_score.desc()).limit(10).all()

    # 转成可 JSON 序列化的列表
    leaderboard_data = [
        {
            "nickname": player.nickname,
            "score": player.game_score,
            "time": player.game_time,
        }
        for player in players
    ]

    return jsonify({"code": 200, "data": leaderboard_data})


def start():
    data = request.get_json()  # 从请求体里解析 JSON
    nickname = data.get("nickname", "").strip()
    if not nickname:
        return jsonify({"code": 400, "msg": "昵称不能为空"})

    # 保存到数据库
    player = Games(nickname=nickname)
    db.session.add(player)
    db.session.commit()
    return jsonify({"code": 200, "msg": "success", "data": player.to_dict()})


def end():
    data = request.get_json()
    userid = data.get("userid", 0)
    nickname = data.get("nickname", "").strip()
    score = data.get("score", 0)
    time = data.get("time", 0)

    if not userid:
        return jsonify({"code": 400, "msg": "用户不能为空"})

    # 查找已有玩家
    player = Games.query.filter_by(id=userid).first()
    if player:
        # 更新分数和游戏时间
        player.game_score = score
        player.game_time = time
    else:
        # 如果不存在，创建新玩家
        player = Games(nickname=nickname, game_score=score, game_time=time)
        db.session.add(player)

    db.session.commit()
    return jsonify({"code": 200, "msg": "更新成功"})
