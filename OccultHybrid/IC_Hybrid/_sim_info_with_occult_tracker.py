from sims.occult.occult_tracker import OccultTracker
from sims.occult.occult_tuning import OccultTuning
from sims.occult.sim_info_with_occult_tracker import SimInfoWithOccultTracker
from sims4.log import Logger
from OccultHybrid.CoreLib.TD1_OccultHybrid_Decorator import to_decorate as inject_to

logger = Logger('TD1 SimInfoWithOccultTracker', default_owner='TwelfthDoctor1')


@inject_to(SimInfoWithOccultTracker, "add_trait")
def add_trait(original, self, trait, from_load=False, **kwargs):
    # Hybrid Loading Fix - Force from_load to False, bypassing check for invalid loaded occult which removes all but
    # one occult
    return original(self, trait, from_load=False, **kwargs)

