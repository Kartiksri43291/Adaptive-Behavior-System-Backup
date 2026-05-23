import React, { useEffect, useState, useCallback ,useRef} from 'react';
import { useInView } from 'react-intersection-observer';
import { ArrowLeft, StarIcon, Loader2 } from 'lucide-react';
import { Button } from '@/components/ui/button';


interface NewProduct {
  title: string;
  price: string;
  discount: string;
  product_url: string;
  image_link: string;
  description: string;
  rating: string;
  source: string;
  category: string;
}

interface SearchResultsProps {
  query: string;
  onClearSearch: () => void;
}

const formatPrice = (price: string) => {
  const numeric = Number(price.replace(/[^\d]/g, ''));
  return isNaN(numeric) ? price : `₹${numeric.toLocaleString('en-IN')}`;
};
const SearchResults: React.FC<SearchResultsProps> = ({ query, onClearSearch }) => {
  const [isTracking, setIsTracking] = useState(false);
  const [productRows, setProductRows] = useState<NewProduct[][]>([]);
  const [pipeline, setPipeline] = useState<NewProduct[][]>([]);
  const [offset, setOffset] = useState<number>(0);
  const [hasMore, setHasMore] = useState<boolean>(true);
  const [loading, setLoading] = useState<boolean>(false);
  const [isSearchMode, setIsSearchMode] = useState<boolean>(true);

  const limit = 24;
  const rowSize = 4;

  const { ref, inView } = useInView({ threshold: 1.0 });

  // 🕒 User Behavior Tracking Refs
  const entryTimeRef = useRef<number>(Date.now());
  const maxScrollRef = useRef<number>(0);
  const clickCountRef = useRef<number>(0);
  const rowRefs = useRef<(HTMLDivElement | null)[]>([]);


  // 🔁 Prefetch rows into pipeline
  const prefetchRows = useCallback(async () => {
    if (loading || !hasMore) return;
    setLoading(true);
    try {
      const response = await fetch(
        `http://localhost:8000/api/search?query=${encodeURIComponent(query)}&offset=${offset}&limit=${limit}`
      );
      const raw = await response.json();

      // 🔍 Debug (keep during testing)
      console.log("API raw response:", raw);

      // ✅ Safe parsing (no early exit)
      let data: NewProduct[] = [];

      if (Array.isArray(raw)) {
        data = raw;
      } else if (raw && Array.isArray(raw.products)) {
        // optional fallback if backend ever returns { products: [...] }
        data = raw.products;
      } else {
        console.error("Invalid API response format:", raw);
        data = []; // fallback instead of breaking UI
      }
      const newRows: NewProduct[][] = [];

      for (let i = 0; i < data.length; i += rowSize) {
        const row = data.slice(i, i + rowSize);
        if (row.length > 0) newRows.push(row);
      }

      if (newRows.length === 0) {
        console.warn("Empty response received")
        return;
      }

      setPipeline((prev) => [...prev, ...newRows]);
      setOffset((prev) => prev + data.length);
      if (data.length === 0) setHasMore(false);
    } catch (err) {
      console.error('Error prefetching:', err);
      setHasMore(false);
    } finally {
      setLoading(false);
    }
  }, [loading, hasMore, query, offset]);

  // ➕ Load one row from pipeline
  const loadNextRow = () => {
    if (pipeline.length > 0) {
      setProductRows((prev) => [...prev, pipeline[0]]);
      setPipeline((prev) => prev.slice(1));
    }
  };

 const hasTrackedRef = useRef(false);

  // 🔁 Initial fetch on new search
  useEffect(() => {
    const init = async () => {
      setIsSearchMode(true);
      setProductRows([]);
      setPipeline([]);
      setOffset(0);
      setHasMore(true);
      setLoading(true);
      try {
        const response = await fetch(
          `http://localhost:8000/api/search?query=${encodeURIComponent(query)}&offset=${offset}&limit=${limit}`
        );
        const raw = await response.json();

        // 🔍 Debug (keep during testing)
        console.log("API raw response:", raw);

      // ✅ Safe parsing (no early exit)
        let data: NewProduct[] = [];

        if (Array.isArray(raw)) {
          data = raw;
        } else if (raw && Array.isArray(raw.products)) {
        // optional fallback if backend ever returns { products: [...] }
          data = raw.products;
        } else {
          console.error("Invalid API response format:", raw);
          data = []; // fallback instead of breaking UI
        }
        const initialRows: NewProduct[][] = [];

        for (let i = 0; i < data.length; i += rowSize) {
          const row = data.slice(i, i + rowSize);
          if (row.length > 0) initialRows.push(row);
        }

        setProductRows(initialRows.slice(0, 3));
        setPipeline(initialRows.slice(3));
        setOffset(data.length);
        if (data.length === 0) setHasMore(false);
      } catch (err) {
        console.error('Init fetch error:', err);
        setHasMore(false);
      } finally {
        setLoading(false);
      }
    };
    init();
  }, [query]);

  // 👀 Scroll observer (infinite scroll)
  useEffect(() => {
    if (inView) {
      if (pipeline.length > 0) {
        loadNextRow();
      } else {
        prefetchRows();
      }
    }
  }, [inView, pipeline, prefetchRows]);

  useEffect(() => {
    entryTimeRef.current = Date.now();
    clickCountRef.current = 0;

    const handleClick = () => {
      clickCountRef.current += 1;
    };

    window.addEventListener('click', handleClick);

    return () => {
      window.removeEventListener('click', handleClick);
    };
  }, [query]);

  return (
    <div className="container-custom py-8">
      {/* Header */}
      <div className="flex items-center justify-between mb-6">
        <div>
          <h1 className="text-2xl font-bold mb-2">Search Results</h1>
          <p className="text-gray-600">
            Showing {productRows.reduce((acc, row) => acc + row.length, 0)} products
          </p>
        </div>
        <Button
  variant="outline"
  onClick={async () => {
    if (!hasTrackedRef.current) {
      hasTrackedRef.current = true;

      setIsTracking(true); // 🔥 start loading

      const timeSpent = Math.floor((Date.now() - entryTimeRef.current) / 1000);
      const scrollDepth = productRows.reduce((acc, row) => acc + row.length, 0);
      const clickCount = clickCountRef.current;

      console.log("🏠 Back to Home Track:", { query, timeSpent, scrollDepth, clickCount });

      try {
        await fetch('http://localhost:8000/api/track_user_behavior', {
          method: 'POST',
          headers: { 'Content-Type': 'application/json' },
          body: JSON.stringify({ query, timeSpent, scrollDepth, clickCount }),
        });
      } catch (err) {
        console.error("Tracking error:", err);
      }

      setIsTracking(false); // 🔥 done
    }

    setIsSearchMode(false);
    onClearSearch(); // 🔥 navigate AFTER tracking
  }}
>
  <ArrowLeft className="mr-2 h-4 w-4" />
  Back to Home
</Button>

      </div>
      {/* 🔥 Tracking Loader */}
      {isTracking && (
        <div className="flex justify-center items-center py-6 text-indigo-600">
          <Loader2 className="animate-spin mr-2" />
          Updating your interests...
        </div>
      )}
      {/* Product Grid */}
      {productRows.length === 0 && !loading && offset > 0 ? (
        <p className="text-muted-foreground">No products found.</p>
      ) : (
        <div className="grid grid-cols-1 sm:grid-cols-2 md:grid-cols-3 lg:grid-cols-4 gap-6">
          {productRows.flat().map((product, index) => (
            <a
              key={index}
              href={product.product_url}
              target="_blank"
              rel="noopener noreferrer"
              className="block rounded-xl border border-gray-300 shadow-sm bg-white hover:bg-indigo-50 hover:shadow-lg hover:border-indigo-300 transform hover:-translate-y-1 transition duration-300 ease-in-out overflow-hidden"
            >
              <div className="flex flex-col h-full">
                <div className="w-full h-56 bg-gray-100">
                  <img
                    src={product.image_link}
                    alt={product.title}
                    className="w-full h-full object-contain p-4"
                  />
                </div>
                <div className="flex-1 p-4 flex flex-col justify-between">
                  <div>
                    <h3 className="text-base font-semibold text-gray-900 hover:text-blue-600 transition-colors duration-200 line-clamp-3 leading-snug tracking-tight">{product.title}</h3>
                    <p className="text-sm text-gray-500 mt-1 capitalize">{product.category}</p>
                    <div className="flex items-center mt-2">
                      <div className="flex items-center">
                        {[...Array(5)].map((_, i) => (
                          <StarIcon
                            key={i}
                            className={`h-4 w-4 ${i < Math.floor(Number(product.rating)) ? 'text-yellow-400' : 'text-gray-300'}`}
                            fill={i < Math.floor(Number(product.rating)) ? 'currentColor' : 'none'}
                          />
                        ))}
                      </div>
                      <span className="text-sm text-gray-500 ml-2">({product.rating})</span>
                    </div>
                  </div>
                  <div className="mt-4">
                    <div className="flex items-center space-x-2">
                      <span className="text-lg font-bold text-gray-900">{formatPrice(product.price)}</span>
                    </div>
                    {product.discount !== 'N/A' && !isNaN(Number(product.discount)) && (
                      <span className="inline-flex items-center gap-1 bg-violet-100 text-violet-800 text-xs font-semibold px-2.5 py-1 rounded-md border border-violet-200">
                        {product.discount}% OFF
                      </span>
                    )}
                  </div>
                </div>
              </div>
            </a>
          ))}
        </div>
      )}

      {/* Scroll Detector */}
      <div ref={ref} className="h-16 mt-10 flex items-center justify-center">
        {loading && <Loader2 className="h-6 w-6 text-indigo-500 animate-spin" />}
        {!hasMore && <p className="text-gray-500">You've reached the end of the results.</p>}
      </div>
    </div>
  );
};

export default SearchResults;   
