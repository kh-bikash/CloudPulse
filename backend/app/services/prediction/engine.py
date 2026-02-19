import numpy as np
from sklearn.linear_model import LinearRegression
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from sqlalchemy import func
from app.models.billing_resource import BillingRecord
from app.models.user_cloud import CloudAccount
from datetime import datetime, timedelta

class PredictionEngine:
    def __init__(self, db: AsyncSession, user_id: int):
        self.db = db
        self.user_id = user_id

    async def predict_next_month(self):
        # Fetch daily costs for the last 30 days
        stmt = select(BillingRecord.date, func.sum(BillingRecord.cost)).join(CloudAccount).where(CloudAccount.owner_id == self.user_id).group_by(BillingRecord.date).order_by(BillingRecord.date)
        result = await self.db.execute(stmt)
        rows = result.all()

        if len(rows) < 3:
            return {"error": "Not enough data points for prediction"}

        # Prepare data for regression
        # X = days from start, y = cost
        start_date = rows[0][0]
        X = []
        y = []
        
        cumulative_cost = 0
        dates = []

        for row in rows:
            # We want to predict cumulative cost by end of month? 
            # Or predict daily cost trend?
            # Requirement: "predict monthly cost"
            # Let's simple linear regression on daily costs
            days_diff = (row[0] - start_date).days
            X.append([days_diff])
            y.append(row[1])
            dates.append(row[0])
        
        # Train model
        model = LinearRegression()
        model.fit(X, y)

        # Predict next 30 days
        last_day = X[-1][0]
        future_X = [[last_day + i] for i in range(1, 31)]
        future_y = model.predict(future_X)
        
        predicted_total = sum(future_y)
        current_total = sum(y)

        # Also predict "Budget Overrun" - assuming budget is $1000 for now (mock)
        budget = 1000.0
        projected_total = current_total + predicted_total # Rough estimate for next rolling window?
        # Actually standard "Projected Month End Cost":
        # Current MTD cost + (Average Daily Cost * Remaining Days)
        # But using regression is "fancier".
        
        return {
            "current_total": current_total,
            "predicted_next_30_days": predicted_total,
            "trend": "increasing" if model.coef_[0] > 0 else "decreasing",
            "forecast_graph": [{"day": i+1, "cost": float(cost)} for i, cost in enumerate(future_y)]
        }
