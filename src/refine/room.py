"""把房间的接合、下部电路和书桌以外的地面维修物件联为一次精修。"""
from joinery import apply as joinery
from folio import apply as folio
from floor import apply as floor
from tail import apply as tail
from last_touch import apply as last_touch
def apply(ctx):
    joinery(ctx)
    floor(ctx)
    folio(ctx)
    tail(ctx)
    last_touch(ctx)
