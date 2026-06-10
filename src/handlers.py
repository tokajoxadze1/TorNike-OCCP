import asyncio
import websockets
from datetime import datetime
from ocpp.v16 import call_result, ChargePoint as OCPPChargePoint
from ocpp.v16.enums import RegistrationStatus
from . import database
from .models import ChargePoint, charge_points

async def handle_charge_point(websocket, path):
    charge_point_id = path.strip("/")
    cp = ChargePoint(id=charge_point_id)
    charge_points[charge_point_id] = cp
    try:
        ocpp_cp = OCPPChargePoint(charge_point_id, websocket)
        await ocpp_cp.start()
    except websockets.exceptions.ConnectionClosed:
        print(f"Connection closed: {charge_point_id}")
    finally:
        if charge_point_id in charge_points:
            del charge_points[charge_point_id]

class CustomChargePoint(OCPPChargePoint):
    async def on_boot_notification(self, **kwargs):
        database.store_message(self.id, "2", "BootNotification", kwargs)
        if hasattr(self, 'charge_point'):
            self.charge_point.status = "Booted"
        return call_result.BootNotificationPayload(
            current_time=datetime.utcnow().isoformat(),
            interval=10,
            status=RegistrationStatus.accepted
        )
    
    async def on_heartbeat(self, **kwargs):
        database.store_message(self.id, "2", "Heartbeat", kwargs)
        if hasattr(self, 'charge_point'):
            self.charge_point.last_seen = datetime.utcnow()
        return call_result.HeartbeatPayload(
            current_time=datetime.utcnow().isoformat()
        )
    
    async def on_status_notification(self, **kwargs):
        database.store_message(self.id, "2", "StatusNotification", kwargs)
        if hasattr(self, 'charge_point'):
            self.charge_point.status = kwargs.get("status", "Unknown")
        return call_result.StatusNotificationPayload()
    
    async def on_authorize(self, **kwargs):
        database.store_message(self.id, "2", "Authorize", kwargs)
        return call_result.AuthorizePayload(id_tag_info={"status": "Accepted"})
    
    async def on_start_transaction(self, **kwargs):
        database.store_message(self.id, "2", "StartTransaction", kwargs)
        return call_result.StartTransactionPayload(
            transaction_id=kwargs.get("transaction_id", 1),
            id_tag_info={"status": "Accepted"}
        )
    
    async def on_stop_transaction(self, **kwargs):
        database.store_message(self.id, "2", "StopTransaction", kwargs)
        return call_result.StopTransactionPayload()
