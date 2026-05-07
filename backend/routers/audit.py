"""Audit trail router"""
from __future__ import annotations

import asyncio
from typing import Optional
from uuid import UUID

from fastapi import APIRouter, Depends, Query

from auth.supabase_auth import UserContext, verify_token
from database.supabase_client import get_supabase

router = APIRouter()


@router.get("")
async def get_audit_logs(
    entity_type: Optional[str] = None,
    entity_id: Optional[str] = None,
    limit: int = Query(50, le=200),
    skip: int = 0,
    user: UserContext = Depends(verify_token),
):
    """
    Retrieve audit logs. Admins see all; others see their department only.
    """
    sb = get_supabase()
    q = (
        sb.table("audit_logs")
        .select("*")
        .order("created_at", desc=True)
        .range(skip, skip + limit - 1)
    )

    if entity_type:
        q = q.eq("entity_type", entity_type)
    if entity_id:
        q = q.eq("entity_id", entity_id)

    # Non-admin: filter to own user_id only
    if user.role not in ("admin", "senior_officer"):
        q = q.eq("user_id", user.user_id)

    res = await asyncio.get_event_loop().run_in_executor(None, lambda: q.execute())
    return {"logs": res.data or [], "total": len(res.data or [])}
