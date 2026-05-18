@app.route('/submittodoitem', methods=['POST'])
def submit_todo():
    data = request.json

    item_name = data['itemName']
    item_description = data['itemDescription']

    collection.insert_one({
        "itemName": item_name,
        "itemDescription": item_description
    })

    return {"message": "Item added successfully"}
