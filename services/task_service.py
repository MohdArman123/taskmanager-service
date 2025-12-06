from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, and_
from db.models.task import Task
from schemas.task_schemas import TaskCreate, TaskUpdate

class TaskService:
    @staticmethod
    async def create_task(db: AsyncSession, user_id: int, task_data: TaskCreate):
        task = Task(
            title=task_data.title,
            description=task_data.description,
            user_id=user_id
        )
        db.add(task)
        await db.commit()
        await db.refresh(task)
        return task
    
    @staticmethod
    async def get_user_tasks(db: AsyncSession, user_id: int, completed: bool = None, skip: int = 0, limit: int = 10):
        query = select(Task).filter(Task.user_id == user_id)
        
        if completed is not None:
            query = query.filter(Task.completed == completed)
        
        query = query.offset(skip).limit(limit)
        result = await db.execute(query)
        return result.scalars().all()
    
    @staticmethod
    async def get_task_by_id(db: AsyncSession, task_id: int, user_id: int):
        result = await db.execute(
            select(Task).filter(and_(Task.id == task_id, Task.user_id == user_id))
        )
        return result.scalar_one_or_none()
    
    @staticmethod
    async def update_task(db: AsyncSession, task_id: int, user_id: int, task_data: TaskUpdate):
        task = await db.get(Task, task_id)
        if not task or task.user_id != user_id:
            return None
        
        update_data = task_data.dict(exclude_unset=True)
        for field, value in update_data.items():
            setattr(task, field, value)
        
        await db.commit()
        await db.refresh(task)
        return task
    
    @staticmethod
    async def delete_task(db: AsyncSession, task_id: int, user_id: int):
        task = await db.get(Task, task_id)
        if task and task.user_id == user_id:
            await db.delete(task)
            await db.commit()
            return True
        return False