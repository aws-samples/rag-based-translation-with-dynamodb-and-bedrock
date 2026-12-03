from typing import List, Dict, Any, Optional
from app.services.aws_service import aws_service

async def get_parameters_by_prefix(prefix: str) -> List[Dict[str, Any]]:
    """
    Get parameters from Parameter Store whose name starts with prefix
    """
    return await aws_service.get_parameters_by_prefix(prefix)

async def update_parameter(name: str, value: str) -> bool:
    """
    Update a parameter in Parameter Store
    """
    return await aws_service.update_parameter(name, value)
