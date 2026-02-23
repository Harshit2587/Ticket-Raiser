from rest_framework.decorators import api_view, permission_classes
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from rest_framework.pagination import PageNumberPagination
from rest_framework import status

from django.views.decorators.cache import cache_page

from .models import Ticket
from .serializers import TicketSerializer


@api_view(["GET","POST"])
@permission_classes([IsAuthenticated])
@cache_page(60)
def Ticket_list(request):

    # ---------------- GET ----------------
    if request.method == "GET":

        ordering = request.query_params.get("ordering")
        search = request.query_params.get("search")

        tickets = Ticket.objects.all()

        title = request.query_params.get("title")
        description = request.query_params.get("description")

        # filtering
        if title:
            tickets = tickets.filter(title=title)

        if description:
            tickets = tickets.filter(description=description)

        # search
        if search:
            tickets = tickets.filter(title__icontains=search)

        # ordering
        if ordering:
            tickets = tickets.order_by(ordering)

        # pagination
        paginator = PageNumberPagination()
        paginator.page_size = 2

        paginated_Ticket = paginator.paginate_queryset(tickets, request)
        serializer = TicketSerializer(paginated_Ticket, many=True)

        return paginator.get_paginated_response(serializer.data)

    # ---------------- POST ----------------
    if request.method == "POST":

        serializer = TicketSerializer(data=request.data)

        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


# ---------------- DETAIL ----------------
@api_view(["GET","PUT","DELETE","PATCH"])
@permission_classes([IsAuthenticated])
@cache_page(60)
def Ticket_detail(request, id):

    try:
        ticket = Ticket.objects.get(id=id)
    except Ticket.DoesNotExist:
        return Response({"error": "Ticket not found"}, status=404)

    # GET single
    if request.method == "GET":
        serializer = TicketSerializer(ticket)
        return Response(serializer.data)

    # UPDATE
    if request.method in ["PUT", "PATCH"]:
        serializer = TicketSerializer(ticket, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=400)

    # DELETE
    if request.method == "DELETE":
        ticket.delete()
        return Response({"message": "Ticket deleted"}, status=204)