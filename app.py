import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(page_title='IIITH | Supply Chain AI', layout='wide')
st.sidebar.title('Programme Discovery')
page = st.sidebar.radio('Navigation', ['Overview','Market Opportunity','Target Audience','Competitor Analysis','Proposed Programme','Learning Modules','Revenue Simulation','Launch Roadmap','Sources & Assumptions'])
st.sidebar.divider()
st.sidebar.caption('IIIT Hyderabad | Supply Chain Programme Discovery | Strategic Business Case')

def heading(title, subtitle):
    st.title(title)
    st.caption(subtitle)

def metrics(items):
    cols=st.columns(len(items))
    for col,(label,value) in zip(cols,items): col.metric(label,value)

competitors=pd.DataFrame([
    {'Institute':'IIT Madras + CII','Programme':'Supply Chain Management: Data + AI','Fee (₹)':65000,'Duration':'Verify with provider','Positioning':'Recorded content, no coding'},
    {'Institute':'IIT Delhi','Programme':'AI for Supply Chain & Operations','Fee (₹)':120000,'Duration':'6 months','Positioning':'Live online, analytics and AI capstone'},
    {'Institute':'IIIT Hyderabad (Proposed)','Programme':'AI-Powered Supply Chain & Manufacturing','Fee (₹)':125000,'Duration':'4 months','Positioning':'Manufacturing AI and operational decision-making'}])

if page=='Overview':
    heading('AI-Powered Supply Chain & Manufacturing','Proposed Executive Education Programme')
    st.info('Status: Market Validation Required')
    metrics([('Duration','4 Months'),('Indicative Fee','₹1.25 Lakh'),('Pilot Cohort','40'),('Gross Revenue Potential','₹50 Lakh')])
    st.divider()
    st.subheader('Strategic Opportunity')
    st.write('Organisations are exploring AI for demand forecasting, inventory management, procurement, production planning and manufacturing efficiency. The opportunity is to equip working professionals to identify, evaluate and implement AI use cases.')
    st.subheader('Proposed Differentiation')
    for x in ['Manufacturing-specific AI use cases','Decision-oriented analytics for managers','Applied capstone using operational data','Executive-friendly learning with practical implementation']: st.markdown('- '+x)
    st.warning('The fee, cohort size, duration and revenue are proposed assumptions, not confirmed institutional decisions.')

elif page=='Market Opportunity':
    heading('Market Opportunity','Why an AI-led supply chain and manufacturing programme?')
    st.subheader('The business problem')
    data=pd.DataFrame([['Demand volatility','Forecasting','Compare baseline and ML forecasts'],['Inventory imbalance','Inventory optimisation','Evaluate service level and stock trade-offs'],['Unplanned downtime','Predictive maintenance','Identify potential equipment failures'],['Quality defects','Computer vision','Evaluate automated inspection'],['Procurement risk','Supplier analytics','Score suppliers using operational KPIs']],columns=['Business challenge','AI opportunity','Proposed practical application'])
    st.dataframe(data,hide_index=True,use_container_width=True)
    st.subheader('Why now?')
    st.write('AI is transforming supply chains from reactive, cost-driven operations into intelligent, predictive and resilient business ecosystems, creating an urgent need for professionals who can lead this transition')
    st.link_button('IIT Delhi programme benchmark','https://cepqip.iitd.ac.in/post/program/executive-management-programme-in-ai-for-supply-chain-and-operations-batch-4')
    st.link_button('IIT Madras + CII programme benchmark','https://code.iitm.ac.in/scm-data-ai')
    st.subheader('Validation before launch')
    st.write('Interview 15–20 operations leaders, survey at least 100 relevant professionals, and test willingness to pay. These are proposed research targets, not completed research.')

elif page=='Target Audience':
    heading('Target Audience','Primary and secondary learner segments')
    audience=pd.DataFrame([['Supply chain managers','Demand planning, inventory and service levels','High'],['Manufacturing and plant managers','Downtime, throughput and quality','High'],['Procurement managers','Supplier risk and sourcing','Medium'],['Logistics managers','Network and delivery optimisation','Medium'],['Consultants and analysts','AI-led operational transformation','Medium']],columns=['Persona','Business priority','Proposed priority'])
    st.dataframe(audience,hide_index=True,use_container_width=True)
    st.subheader('Ideal learner profile')
    st.write('Working professionals in supply chain, operations or manufacturing. Indicative experience: 5–15 years. Exact eligibility requires institutional approval.')
    st.subheader('Buyer hypothesis')
    st.write('Primary: individual professionals seeking career progression. Secondary: enterprise L&D teams sponsoring operations managers. Validate both through interviews.')

elif page=='Competitor Analysis':
    heading('Competitor Benchmarking','Officially published fees versus proposed pricing')
    st.dataframe(competitors,hide_index=True,use_container_width=True)
    fig=px.bar(competitors,x='Institute',y='Fee (₹)',color='Institute',text_auto=',',title='Programme fee comparison (₹, before GST where applicable)')
    fig.update_layout(showlegend=False)
    st.plotly_chart(fig,use_container_width=True)
    st.caption('IIT Delhi and IIT Madras fees exclude GST. IIITH fee is a proposed assumption; verify tax treatment and current programme details.')
    st.subheader('Competitive positioning')
    st.write('Differentiate through a manufacturing-specific capstone, practical AI evaluation and implementation roadmap rather than competing on AI fundamentals alone.')

elif page=='Proposed Programme':
    heading('Proposed Programme','A decision-oriented executive learning experience')
    metrics([('Duration','4 months'),('Indicative fee','₹1.25 lakh'),('Format','Weekend / blended'),('Pilot','40 learners')])
    st.subheader('Value proposition')
    st.write('Enable operations and supply chain professionals to translate AI opportunities into measurable business outcomes, evaluate solutions and lead implementation.')
    st.subheader('Proposed delivery model')
    st.write('Live sessions, industry case discussions, guided assignments and a capstone. Faculty, schedule, certification and delivery partners are subject to IIITH approval.')
    st.subheader('Expected learner outcomes')
    st.write('Build a use-case portfolio, define operational KPIs, assess data readiness and present an AI implementation business case.')

elif page=='Learning Modules':
    heading('Learning Modules','Indicative four-month curriculum')
    modules=pd.DataFrame([[1,'Supply chain strategy and AI foundations','Map value chain and identify use cases'],[2,'Demand forecasting and inventory analytics','Compare forecasting models and inventory policies'],[3,'Procurement and logistics intelligence','Supplier risk and network decisions'],[4,'Smart manufacturing and quality analytics','Predictive maintenance and defect detection'],[5,'Generative AI and implementation governance','Evaluate copilots, data risks and adoption'],[6,'Industry capstone','Build a measurable implementation business case']],columns=['Module','Topic','Practical outcome'])
    st.dataframe(modules,hide_index=True,use_container_width=True)
    st.subheader('Capstone options')
    for x in ['Demand forecasting for a multi-SKU manufacturer','Predictive maintenance prioritisation','Inventory optimisation for a distribution network','Supplier risk scoring dashboard']: st.markdown('- '+x)
    st.caption('Curriculum is a proposal, not an approved IIITH syllabus.')

elif page=='Revenue Simulation':
    heading('Revenue Simulation','Interactive pilot cohort business case')
    fee=st.slider('Programme fee (₹)',50000,200000,125000,5000)
    seats=st.slider('Cohort size',20,100,40,5)
    discount=st.slider('Average discount (%)',0,30,0,5)
    fixed=st.number_input('Fixed programme cost (₹)',0,10000000,1500000,100000)
    variable=st.number_input('Variable cost per learner (₹)',0,100000,10000,1000)
    net_fee=fee*(1-discount/100)
    revenue=net_fee*seats
    cost=fixed+variable*seats
    profit=revenue-cost
    fmt=lambda x:f'₹{x/100000:.2f} Lakh'
    metrics([('Net revenue',fmt(revenue)),('Total cost',fmt(cost)),('Contribution',fmt(profit))])
    st.caption('Illustrative model; costs and discounts are editable assumptions. Taxes, partner revenue share and additional overheads are excluded.')
    scenarios=pd.DataFrame([{'Cohort':n,'Revenue':net_fee*n,'Cost':fixed+variable*n,'Contribution':(net_fee-variable)*n-fixed} for n in [25,40,60]])
    st.plotly_chart(px.bar(scenarios,x='Cohort',y=['Revenue','Cost','Contribution'],barmode='group',title='Cohort scenarios (₹)'),use_container_width=True)
    if net_fee>variable:
        import math
        st.metric('Break-even learners',math.ceil(fixed/(net_fee-variable)))
    else: st.error('Break-even is not achievable with the current fee and variable cost.')

elif page=='Launch Roadmap':
    heading('90-Day Launch Roadmap','Proposed validation and launch plan')
    for title,items in [('Days 1–30 | Discover',['Conduct employer and learner interviews','Benchmark competing programmes','Test learner pain points and pricing']),('Days 31–60 | Design',['Validate curriculum with industry experts','Finalise faculty and delivery model','Build landing page and lead-generation campaign']),('Days 61–90 | Launch readiness',['Run webinar and pilot outreach','Review applications and conversion','Confirm cohort viability and institutional approvals'])]:
        with st.expander(title,expanded=True):
            for item in items: st.markdown('- '+item)
    st.subheader('Go / no-go criteria')
    st.write('Proposed: sufficient qualified applications, viable cohort economics and institutional approval. Thresholds should be agreed before campaign launch.')

elif page=='Sources & Assumptions':
    heading('Sources & Assumptions','Research references and model limitations')
    st.markdown('**Official programme benchmarks**')
    st.markdown('- [IIT Delhi – Executive Programme in AI for Supply Chain & Operations](https://cepqip.iitd.ac.in/post/program/executive-programme-in-ai-for-supply-chain-and-operations-batch-4): ₹1,20,000 + GST, 6 months.')
    st.markdown('- [IIT Madras + CII – Supply Chain Management: Data + AI](https://code.iitm.ac.in/scm-data-ai): ₹65,000 + GST; delivery and duration should be verified.')
    st.subheader('Proposed assumptions')
    st.write('Fee: ₹1.25 lakh; duration: four months; pilot: 40 learners; fixed cost: ₹15 lakh; variable cost: ₹10,000 per learner. All require validation.')
    st.write('This dashboard is an independent programme discovery proposal, not an official institutional announcement. No primary market survey or confirmed faculty commitment is represented.')
