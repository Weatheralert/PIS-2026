from domain.request import Request
from domain.events import RequestCreated, RequestAssigned, RequestActivated


class RequestCommandHandler:
    def __init__(self, write_repo, projection):
        self.write_repo = write_repo
        self.projection = projection

    def handle_create(self, id, coordinator_id, zone_id):
        req = Request.create(id, coordinator_id, zone_id)
        self.write_repo.save(req)
        for e in req.events:
            self.projection.project(e)
        req.events.clear()

    def handle_assign_group(self, id, group_id):
        req = self.write_repo.get(id)
        req.assign_group(group_id)
        self.write_repo.save(req)
        for e in req.events:
            self.projection.project(e)
        req.events.clear()

    def handle_activate(self, id):
        req = self.write_repo.get(id)
        req.activate()
        self.write_repo.save(req)
        for e in req.events:
            self.projection.project(e)
        req.events.clear()
