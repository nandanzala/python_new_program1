from collections import defaultdict
from datetime import datetime

transactions = [
    {"user_id": 1, "amount": 500, "type": "credit", "timestamp": "2024-01-01 10:00:00", "status": "completed"},
    {"user_id": 1, "amount": 200, "type": "debit", "timestamp": "2024-01-01 11:00:00", "status": "completed"},
    {"user_id": 1, "amount": 100, "type": "debit", "timestamp": "2024-01-01 11:05:00", "status": "failed"},
    {"user_id": 2, "amount": 1000, "type": "credit", "timestamp": "2024-01-01 10:30:00", "status": "completed"},
    {"user_id": 2, "amount": 1200, "type": "debit", "timestamp": "2024-01-01 11:30:00", "status": "completed"},
    {"user_id": 2, "amount": 300, "type": "credit", "timestamp": "2024-01-01 12:00:00", "status": "completed"},
]

def final_balances(transactions):
    balances = defaultdict(int)
    for tx in transactions:
        if tx["status"] == "completed":
            balances[tx["user_id"]] += tx["amount"] if tx["type"] == "credit" else -tx["amount"]
    return dict(balances)

def detect_suspicious_users(transactions):
    users = defaultdict(list)
    for tx in transactions:
        users[tx["user_id"]].append(tx)

    suspicious = []
    for user_id, txs in users.items():
        completed = [tx for tx in txs if tx["status"] == "completed"]
        credit = sum(tx["amount"] for tx in completed if tx["type"] == "credit")
        debit = sum(tx["amount"] for tx in completed if tx["type"] == "debit")

        reasons = []
        if debit > credit:
            reasons.append("Total debit exceeds total credit")

        for tx in completed:
            if tx["type"] == "debit" and credit and tx["amount"] > credit * 0.7:
                reasons.append("Debit exceeds 70% of credited amount")
                break

        times = sorted(datetime.strptime(tx["timestamp"], "%Y-%m-%d %H:%M:%S") for tx in completed)
        for i in range(len(times)):
            count = sum((times[j] - times[i]).total_seconds() <= 3600 for j in range(i, len(times)))
            if count > 3:
                reasons.append("More than 3 transactions in one hour")
                break

        if reasons:
            suspicious.append({"user_id": user_id, "reasons": reasons})

    return suspicious

def latest_valid_transaction(transactions):
    latest = {}
    for tx in transactions:
        if tx["status"] != "completed":
            continue
        uid = tx["user_id"]
        if uid not in latest or tx["timestamp"] > latest[uid]["timestamp"]:
            latest[uid] = tx
    return latest
