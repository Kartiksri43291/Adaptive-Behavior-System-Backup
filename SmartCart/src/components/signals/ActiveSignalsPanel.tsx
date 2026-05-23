import React,{useEffect,useState} from 'react';
import {
  Sheet,
  SheetContent,
  SheetHeader,
  SheetTitle,
  SheetTrigger,
} from '@/components/ui/sheet';

import {ScrollArea} from '@/components/ui/scroll-area';
import {Skeleton} from '@/components/ui/skeleton';

import {
  Activity,
  Clock,
  MousePointerClick,
  ArrowDownWideNarrow
} from 'lucide-react';

interface UserSignal{
  query?:string;
  time_spent?:number|string;
  click_count?:number;
  scroll_depth?:number|string;
  timestamp?:string;
  date?:string;
  time?:string;
}

const formatTime=(s:UserSignal)=>{

  if(s.timestamp){

    const d=new Date(s.timestamp);

    if(!isNaN(d.getTime())){
      return d.toLocaleString();
    }

    return s.timestamp;
  }

  if(s.date || s.time){
    return `${s.date ?? ''} ${s.time ?? ''}`.trim();
  }

  return '';
};

const formatDuration=(v:UserSignal['time_spent'])=>{

  if(v===undefined || v===null || v===''){
    return '—';
  }

  const n=typeof v==='string'
    ? parseFloat(v)
    : v;

  if(isNaN(n as number)){
    return String(v);
  }

  return `${n}s`;
};

const formatScroll=(v:UserSignal['scroll_depth'])=>{

  if(v===undefined || v===null || v===''){
    return '—';
  }

  const n=typeof v==='string'
    ? parseFloat(v)
    : v;

  if(isNaN(n as number)){
    return String(v);
  }

  const pct=n<=1
    ? Math.round((n as number)*100)
    : Math.round(n as number);

  return `${pct/4 - 1} rows explored`;
};

const SignalCard:React.FC<{
  signal:UserSignal;
  subtle?:boolean;
}>=({
  signal,
  subtle
})=>(

  <div
    className={`
      group
      rounded-2xl
      border
      border-slate-200/80
      bg-white
      transition-all
      duration-300
      hover:shadow-lg
      hover:border-primary/30
      ${
        subtle
          ? 'p-4 shadow-sm'
          : 'p-4 shadow-sm hover:-translate-y-0.5'
      }
    `}
  >

    <h4
      className={`
        font-montserrat
        font-semibold
        text-slate-900
        leading-snug
        line-clamp-2
        ${
          subtle
            ? 'text-sm'
            : 'text-[15px]'
        }
      `}
    >
      {signal.query || 'Untitled signal'}
    </h4>

    <div
      className={`
        mt-3
        flex
        flex-wrap
        gap-x-4
        gap-y-2
        text-xs
        text-slate-600
      `}
    >

      <span className="inline-flex items-center gap-1.5">

        <Clock className="h-3.5 w-3.5 text-slate-400"/>

        <span className="font-medium text-slate-700">
          {formatDuration(signal.time_spent)}
        </span>

      </span>

      <span className="inline-flex items-center gap-1.5">

        <MousePointerClick className="h-3.5 w-3.5 text-slate-400"/>

        <span className="font-medium text-slate-700">
          {signal.click_count ?? 0} clicks
        </span>

      </span>

      <span className="inline-flex items-center gap-1.5">

        <ArrowDownWideNarrow className="h-3.5 w-3.5 text-slate-400"/>

        <span className="font-medium text-slate-700">
          {formatScroll(signal.scroll_depth)}
        </span>

      </span>

    </div>

    <p
      className="
        mt-2
        text-[10px]
        uppercase
        tracking-wide
        text-slate-400
      "
    >
      {formatTime(signal)}
    </p>

  </div>
);

const ActiveSignalsPanel:React.FC=()=>{

  const [open,setOpen]=useState(false);

  const [signals,setSignals]=useState<UserSignal[] | null>(null);

  const [loading,setLoading]=useState(false);

  const [error,setError]=useState<string | null>(null);

  useEffect(()=>{

    if(!open){
        return;
    }

    setLoading(true);

    setError(null);

    fetch('http://localhost:8000/api/user-signals')

        .then((r)=>{

        if(!r.ok){
            throw new Error(`HTTP ${r.status}`);
        }

        return r.json();
        })

        .then((data)=>{

        const list:Array<UserSignal>=Array.isArray(data)
            ? data
            : Array.isArray(data?.signals)
            ? data.signals
            : Array.isArray(data?.logs)
                ? data.logs
                : [];

        const sorted=[...list].sort((a,b)=>{

            const ta=new Date(a.timestamp ?? '').getTime() || 0;

            const tb=new Date(b.timestamp ?? '').getTime() || 0;

            return tb-ta;
        });

        setSignals(sorted);
        })

        .catch((e)=>{

        setError(
            e.message ?? 'Failed to load'
        );
        })

        .finally(()=>{

        setLoading(false);
        });

    },[open]);

  const recent=signals?.slice(0,6) ?? [];

  const older=signals?.slice(6) ?? [];

  return(

    <Sheet
      open={open}
      onOpenChange={setOpen}
    >

      <SheetTrigger asChild>

        <button
          type="button"
          className="
            inline-flex
            items-center
            gap-2
            rounded-full
            border
            border-slate-200
            bg-white
            px-3.5
            py-1.5
            text-xs
            font-medium
            text-slate-700
            shadow-sm
            transition-all
            hover:border-primary/40
            hover:text-primary
            hover:shadow-md
          "
          aria-label="View active signals"
        >

          <span className="relative flex h-2 w-2">

            <span
              className="
                absolute
                inline-flex
                h-full
                w-full
                animate-ping
                rounded-full
                bg-emerald-400
                opacity-75
              "
            />

            <span
              className="
                relative
                inline-flex
                h-2
                w-2
                rounded-full
                bg-emerald-500
              "
            />

          </span>

          Active Signals

        </button>

      </SheetTrigger>

      <SheetContent
        side="right"
        className="
          w-full
          sm:max-w-md
          p-0
          bg-[#fafafa]
        "
      >

        <SheetHeader
          className="
            px-6
            pt-6
            pb-4
            border-b
            bg-white/90
            backdrop-blur-sm
          "
        >

          <SheetTitle
            className="
              flex
              items-center
              gap-2
              font-montserrat
              text-lg
            "
          >

            <Activity className="h-4 w-4 text-primary"/>

            Active Signals

          </SheetTitle>

          <p
            className="
              text-xs
              text-slate-500
              mt-1
            "
          >
            Live snapshot of your recent browsing intent.
          </p>

        </SheetHeader>

        <ScrollArea className="h-[calc(100vh-92px)]">

          <div className="px-6 py-6 space-y-8">

            {loading && (

              <div className="space-y-3">

                {[...Array(4)].map((_,i)=>(

                  <Skeleton
                    key={i}
                    className="
                      h-24
                      rounded-2xl
                    "
                  />

                ))}

              </div>

            )}

            {error && !loading && (

              <div
                className="
                  rounded-2xl
                  border
                  border-red-100
                  bg-red-50/50
                  p-4
                  text-sm
                  text-red-600
                "
              >
                Couldn't load signals: {error}
              </div>

            )}

            {!loading &&
              !error &&
              signals &&
              signals.length===0 && (

              <div
                className="
                  rounded-2xl
                  border
                  bg-white
                  p-6
                  text-center
                  text-sm
                  text-slate-500
                "
              >
                No signals captured yet.
              </div>

            )}

            {!loading &&
              !error &&
              recent.length>0 && (

              <section>

                <div
                  className="
                    flex
                    items-center
                    justify-between
                    mb-3
                  "
                >

                  <h3
                    className="
                      text-xs
                      font-semibold
                      uppercase
                      tracking-wider
                      text-slate-500
                    "
                  >
                    Recent Signals
                  </h3>

                  <span
                    className="
                      text-[10px]
                      text-slate-400
                    "
                  >
                    {recent.length}
                  </span>

                </div>

                <div className="space-y-3">

                  {recent.map((s,i)=>(

                    <SignalCard
                      key={`r-${i}`}
                      signal={s}
                    />

                  ))}

                </div>

              </section>

            )}

            {!loading &&
              !error &&
              older.length>0 && (

              <section>

                <div
                  className="
                    flex
                    items-center
                    justify-between
                    mb-3
                  "
                >

                  <h3
                    className="
                      text-xs
                      font-semibold
                      uppercase
                      tracking-wider
                      text-slate-500
                    "
                  >
                    Full Activity
                  </h3>

                  <span
                    className="
                      text-[10px]
                      text-slate-400
                    "
                  >
                    {older.length}
                  </span>

                </div>

                <div className="space-y-2">

                  {older.map((s,i)=>(

                    <SignalCard
                      key={`o-${i}`}
                      signal={s}
                      subtle
                    />

                  ))}

                </div>

              </section>

            )}

          </div>

        </ScrollArea>

      </SheetContent>

    </Sheet>
  );
};

export default ActiveSignalsPanel;