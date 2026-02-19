from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from app.models.billing_resource import Resource, Optimization

class OptimizationEngine:
    def __init__(self, db: AsyncSession):
        self.db = db

    async def run_analysis(self):
        """
        Analyze all resources and generate optimization recommendations.
        """
        # Fetch all resources
        result = await self.db.execute(select(Resource))
        resources = result.scalars().all()

        optimizations = []
        for resource in resources:
            # Check for Idle Instances
            if resource.type == "EC2" and resource.status == "running":
                # Mock CPU check - in real world check CloudWatch metrics
                # For demo/mock, we look at metrics field if populated, or random for now?
                # Actually relying on MockAdapter's metrics
                cpu = resource.metrics.get("cpu_avg", 10.0)
                if cpu < 1.0: # Extremely low utilization
                    opt = Optimization(
                        resource_id=resource.id,
                        type="Idle Instance",
                        severity="High",
                        description=f"Instance {resource.name} is idle (CPU < 1%). Consider stopping.",
                        estimated_savings=50.0, # Mock savings
                        status="open"
                    )
                    optimizations.append(opt)

            # Check for Unattached Volumes
            if resource.type == "EBS" and resource.status == "available":
                 opt = Optimization(
                    resource_id=resource.id,
                    type="Unattached Volume",
                    severity="Medium",
                    description=f"Volume {resource.resource_id} is unattached.",
                    estimated_savings=15.0,
                    status="open"
                )
                 optimizations.append(opt)

        # Save optimizations
        count = 0
        for opt in optimizations:
            # Check for duplicates? For now just add
            self.db.add(opt)
            count += 1
        
        await self.db.commit()
        return count
