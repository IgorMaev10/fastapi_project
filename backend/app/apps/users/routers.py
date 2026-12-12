# import sentry_sdk
from fastapi import APIRouter, status, Depends, Request, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from apps.users.models import User
from apps.users.schemas import CreateUserSchema, UserBaseSchema, IDSchema, UserInfoSchema
from utils.bs_logging import logger
from apps.dependencies.database import get_async_session
from apps.users.crud import user_manager
from apps.auth.dependencies import get_current_user

# logger.error('Something bad happened.')
# logger.info('Log message with structured logging.', extra={
#     'item': "Orange Soda",
#     'price': 100.00
# })

router_users = APIRouter()

@router_users.post('/create', status_code=status.HTTP_201_CREATED)
async def create_user(new_user: CreateUserSchema, session: AsyncSession = Depends(get_async_session)) -> IDSchema:
    """creating users"""
    logger.info(new_user)
    created_user = await user_manager.create_user(new_user, session)
    return created_user

@router_users.get('/my-info')
async def get_user_info(
    user: User = Depends(get_current_user),
) -> UserInfoSchema:
    return user
