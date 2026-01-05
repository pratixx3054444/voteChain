from django.shortcuts import render,HttpResponse,redirect
from django.utils import timezone
from django.urls import reverse
from django.http import HttpResponseRedirect
from datetime import datetime
from evotingclient.models import *
from crypto import Crypto
from django.contrib import messages
from Block import Block,BlockChain

blockchain=BlockChain()
# Create your views here.
def index(request):
    return HttpResponse("This is home")

def home(request):
    adhar=request.session["adhar"]
    db_user=Users.objects.get(adhar_card=adhar)
    state=db_user.sid_id
    print(state)
    
    userData=Announcement.objects.filter(sid=state,created_at=datetime.today())
    context={
        'announcement':userData,
    }
    return render(request,'home.html',context)



def register(request):
    if request.method=="POST":
        aadharno=request.POST.get('aadharno')
        txtpassword=request.POST.get('password')
        state=request.POST.get('state')
        st_state=States.objects.get(id=state)

        password=Crypto(txtpassword)
        key=password.generate_key()
        encrypted_pass=password.encryptdata(key)
        user=Users(adhar_card=aadharno,password=encrypted_pass,key=key,sid_id=st_state)
        user.save()

        return HttpResponseRedirect(reverse('login'))
        
    states=States.objects.all()
    return render(request,'auth-register.html',context={"states":states})

def login(request):
    if request.method == "POST":
        adharno = request.POST.get('aadharno')
        password = request.POST.get('password')

        print("Aadhaar entered:", adharno)

        try:
            user = Users.objects.get(adhar_card=adharno)
        except Users.DoesNotExist:
            messages.error(request, "*Aadhaar number not found")
            return redirect("login")

        crypograph = Crypto()
        key = user.key.encode()
        decrypted_pass = crypograph.decryptdata(user.password, key)

        print("Decrypted password:", decrypted_pass)

        if decrypted_pass == password:
            request.session["adhar"] = adharno
            return redirect("home")
        else:
            messages.error(request, "*Username or password is wrong")
            return redirect("login")

    return render(request, "auth-login.html")


        # print("Adhar crypt :",adhar_crypt.encryptdata(),"\nPassword crypt : ",pass_encrypt.encryptdata())
    return render(request,'auth-login.html')

def user_vote(request):
    adhar=request.session.get("adhar")
    user=Users.objects.get(adhar_card=adhar)
    if request.method=="POST":
        eid=request.POST.get('vote')
        election=Election.objects.get(id=eid)
        election.vote_count=election.vote_count+1
        election.vid=election.vid+str(user.id)+","
        election.save()

        vote_data = {
            "user_id": user.id,
            "election_id": election.id,
            "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        }

        block_number = len(blockchain.chain) + 1
        blockchain.mine(Block(str(vote_data), block_number))

        blockchain.display()
        return redirect("user_vote")
  
    now=timezone.now()

    election=Election.objects.filter(sid=user.sid_id,start_date__lte=now,end_date__gte=now)
    duration=None
    already_voted=False
    for e in election:
        duration=e.end_date-now
        if str(user.id) in e.vid:
            already_voted=True

    context={
        "elections":election,
        "duration":duration,
        "already_voted":already_voted
    }
    return render(request,"user_vote.html",context=context)

def user_parties(request):
    parties=Parties.objects.all()
    context={
        "parties":parties
    }
    return render(request,"user_parties.html",context=context)

def user_candidates(request,id):    
    candidates=Candidates.objects.filter(pid=id)
    context={
        "candidates":candidates
    }
    return render(request,"user_candidates.html",context=context)

def admin_add_election(request):
    if request.method == "POST":
        pid=request.POST.getlist('pid')
        state=request.POST.get('state')
        sdate=request.POST.get('sdate')
        edate=request.POST.get('edate')
         
        sid=States.objects.get(id=state)
        for _id in pid:
            _id=Parties.objects.get(id=_id)
            Election.objects.create(pid=_id,sid=sid,start_date=sdate,end_date=edate)
        return redirect("root_add_election")
        
    parties=Parties.objects.all()
    states=States.objects.all()
    context={
        "parties":parties,
        "states":states
    }
    return render(request,"admin_add_election.html",context=context)

def admin_dahsboard(request):
    if request.method=="POST":
        title=request.POST.get("title")
        desc=request.POST.get("description")
        sid=request.POST.get("state")
        state=States.objects.get(id=sid)
        print(state)
        announement=Announcement(title=title,description=desc,sid=state)
        announement.save()
        return redirect("root_dahsboard")
    

    state=States.objects.all()
    total_users=Users.objects.count
    total_candidates=Candidates.objects.count
    total_parties=Parties.objects.count
    context={
        "states":state,
        "total_users":total_users,
        "total_candidates":total_candidates,
        "total_parties":total_parties
    }
    return render(request,"admin_dashboard.html",context=context)


def admin_add_candidate(request):
    if request.method=="POST":
        cname=request.POST.get("cname")
        cphoto=request.FILES.get("cphoto")
        desc=request.POST.get("description")
        party=request.POST.get("party")

        pid=Parties.objects.get(id=party)
        candidate=Candidates(cname=cname,cphoto=cphoto,description=desc,pid=pid)
        candidate.save()
    parties=Parties.objects.all()
    candidates=Candidates.objects.all()

    context={
        "parties":parties,
        "candidates":candidates
    }
    return render(request,"admin_candidate.html",context=context)

def admin_view_election(request):
    elections=Election.objects.all()

    context={
        "elections":elections
    }
    return render(request,"admin_view_election.html",context=context)

def admin_party(request):
    if request.method == "POST":
        pname=request.POST.get("pname")
        short_form=request.POST.get("short_form")
        pphoto=request.FILES.get("pphoto")
        
        party=Parties(pname=pname,short_form=short_form,pphoto=pphoto)
        party.save()
        return redirect("root_party")
    
    parties=Parties.objects.all()
    context={
        "parties":parties,
    }
    return render(request,"admin_party.html",context=context)

from datetime import datetime

def admin_view_result(request):
    now = datetime.now()
    result = Election.objects.filter(start_date__lte=now, end_date__gte=now)

    context = {
        "elections": result
    }
    return render(request, "admin_view_result.html", context)

def user_result(request):
    now = datetime.now()
    result = Election.objects.filter(start_date__lte=now, end_date__gte=now)

    context = {
        "elections": result
    }
    return render(request, "user_result.html", context)

def user_logout(request):
    request.session.flush()
    return redirect("/")