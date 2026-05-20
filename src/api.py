from flask import Blueprint, jsonify, request

api_bp = Blueprint("api", __name__)

dices = [
    {"numberOfSides": 6},
    {"numberOfSides": 20}
]

@api_bp.route("dices", methods=["GET", "POST"])
def handle_dice_requests():
    if request.method == "GET":
        return jsonify(available_dices=dices)
    else:
        try:
            payload = request.json 

            if not payload["numberOfSides"]:
                raise Exception()
            if not payload["numberOfSides"] > 1:
                raise Exception()
            
            new_dice = {"numberOfSides": payload["numberOfSides"]}

            if new_dice in dices:
                raise Exception()
            
            dices.append(new_dice)

            return {"message": "dice created"}, 201
        except:
            return {"message": "An Unknow Error occured"}, 500