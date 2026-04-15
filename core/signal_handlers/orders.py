from django.db.models.signals import post_save
from django.dispatch.dispatcher import receiver

from core.models.facade import Profile
from core.models.orders import ExecutionResult, Order
from core.utils.facade import set_cached_api_callback_url
from exchange.notifications import trades_notificator

from core.utils.kafka import publish_event


@receiver(post_save, sender=Profile)
def update_cached_api_callback_url(sender, instance, created, **kwargs):
    set_cached_api_callback_url(instance.user_id, instance.api_callback_url)


@receiver(post_save, sender=ExecutionResult)
def order_matched(sender, instance, created, **kwargs):
    er: ExecutionResult = instance

    if er.order_id and er.matched_order_id and (er.order_id - er.matched_order_id > 0) and not er.cancelled:
        # Existing logic (DO NOT REMOVE)
        trades_notificator.add_data(entry=er)

        try:
            publish_event("trades.spot", {
                "trade_id": er.id,
                "order_id": er.order_id,
                "matched_order_id": er.matched_order_id,
                "cancelled": er.cancelled
            })
        except Exception as e:
            print(f"Kafka error: {e}")


@receiver(post_save, sender=Order)
def order_saved(sender, instance, created, **kwargs):
    order: Order = instance

    if created:
        publish_event("orders.spot", {
            "order_id": order.id,
            "user_id": order.user_id,
            "state": order.state
        })
    else:
        publish_event("orders.status", {
            "order_id": order.id,
            "state": order.state
        })