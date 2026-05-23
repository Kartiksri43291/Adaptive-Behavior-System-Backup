import React, {
  useEffect,
  useMemo,
  useState,
  useCallback,
} from 'react';

import { Link } from 'react-router-dom';

import { useQuery } from '@tanstack/react-query';

import ProductCard, {
  Product,
} from '@/components/products/ProductCard';

import ProductSkeleton from '@/components/products/ProductSkeleton';

import SectionHeading from '@/components/ui/section-heading';

import { Button } from '@/components/ui/button';

import { TrendingUp } from 'lucide-react';

import { productService } from '@/services/productService';

import './popular-products.css';

type ProductWithId = Product & {
  id: string;
};

const VISIBLE_COUNT = 8;

const STAGGER_MS = 1000;

const CYCLE_GAP_MS = 7000;

// =============================================================
// Animated Product Wrapper
// =============================================================

interface AnimatedCardProps {
  product: ProductWithId;
  index: number;
}

const AnimatedCard = React.memo(
  ({
    product,
    index,
  }: AnimatedCardProps) => {
    return (
      <div className="pp-fade-card">
        <ProductCard
          product={product}
          index={index}
        />
      </div>
    );
  }
);

AnimatedCard.displayName =
  'AnimatedCard';

// =============================================================
// Popular Products
// =============================================================

const PopularProducts: React.FC = () => {
  // -------------------------------------------------------------
  // Fetch products
  // -------------------------------------------------------------

  const {
    data: products = [],
    isLoading,
  } = useQuery({
    queryKey: ['popular-products'],
    queryFn:
      productService.getPopularProducts,
  });

  // -------------------------------------------------------------
  // Normalize products
  // -------------------------------------------------------------

  const normalizedProducts =
    useMemo<ProductWithId[]>(() => {
      if (!products || products.length === 0)
        return [];

      return products.map(
        (product, index) => ({
          ...product,
          id: `${product.title}-${index}`,
        })
      );
    }, [products]);

  // -------------------------------------------------------------
  // Initial visible products
  // -------------------------------------------------------------

  const initialVisible =
    useMemo<ProductWithId[]>(() => {
      if (
        normalizedProducts.length === 0
      ) {
        return [];
      }

      const shuffled = [
        ...normalizedProducts,
      ];

      for (
        let i = shuffled.length - 1;
        i > 0;
        i--
      ) {
        const j = Math.floor(
          Math.random() * (i + 1)
        );

        [shuffled[i], shuffled[j]] = [
          shuffled[j],
          shuffled[i],
        ];
      }

      return shuffled.slice(
        0,
        Math.min(
          VISIBLE_COUNT,
          shuffled.length
        )
      );
    }, [normalizedProducts]);

  // -------------------------------------------------------------
  // Slots
  // -------------------------------------------------------------

  const [slots, setSlots] = useState<
    ProductWithId[]
  >([]);

  // -------------------------------------------------------------
  // Initialize slots
  // -------------------------------------------------------------

  useEffect(() => {
    if (initialVisible.length > 0) {
      setSlots(initialVisible);
    }
  }, [initialVisible]);

  // -------------------------------------------------------------
  // Pick random replacement
  // -------------------------------------------------------------

  const pickReplacement =
    useCallback((): ProductWithId | null => {
      if (
        normalizedProducts.length === 0
      ) {
        return null;
      }

      return normalizedProducts[
        Math.floor(
          Math.random() *
            normalizedProducts.length
        )
      ];
    }, [normalizedProducts]);

  // -------------------------------------------------------------
  // Staggered refresh scheduler
  // -------------------------------------------------------------

  useEffect(() => {
    if (
      isLoading ||
      normalizedProducts.length <= 1
    ) {
      return;
    }

    let cancelled = false;

    const timeouts: number[] = [];

    const runCycle = () => {
      if (cancelled) return;

      // Replace ALL cards one-by-one
      for (
        let i = 0;
        i < VISIBLE_COUNT;
        i++
      ) {
        const timeout =
          window.setTimeout(() => {
            if (cancelled) return;

            setSlots((prev) => {
              const updated = [
                ...prev,
              ].slice(
                0,
                VISIBLE_COUNT
              );

              if (!updated[i])
                return prev;

              const replacement =
                pickReplacement();

              if (!replacement)
                return prev;

              updated[i] =
                replacement;

              return updated;
            });
          }, i * STAGGER_MS);

        timeouts.push(timeout);
      }

      // Wait for full cycle
      const totalCycleTime =
        VISIBLE_COUNT *
          STAGGER_MS +
        CYCLE_GAP_MS;

      const nextCycleTimeout =
        window.setTimeout(() => {
          runCycle();
        }, totalCycleTime);

      timeouts.push(nextCycleTimeout);
    };

    // Initial delay
    const startDelay =
      window.setTimeout(() => {
        runCycle();
      }, 5000);

    timeouts.push(startDelay);

    return () => {
      cancelled = true;

      timeouts.forEach((id) =>
        clearTimeout(id)
      );
    };
  }, [
    isLoading,
    normalizedProducts,
    pickReplacement,
  ]);

  return (
    <section
      id="popular-products"
      className="section-padding bg-white"
    >
      <div className="container-custom">
        <SectionHeading
          title="Popular Products"
          subtitle="Top-rated products loved by our customers"
          alignment="left"
          action={
            <Button
              variant="ghost"
              size="sm"
              asChild
            >
              <Link to="/popular">
                View All{' '}
                <TrendingUp className="ml-1 h-4 w-4" />
              </Link>
            </Button>
          }
        />

        {isLoading ||
        slots.length === 0 ? (
          <div className="grid grid-cols-1 sm:grid-cols-2 md:grid-cols-3 lg:grid-cols-4 gap-4 md:gap-6">
            <ProductSkeleton
              count={VISIBLE_COUNT}
            />
          </div>
        ) : (
          <div className="grid grid-cols-1 sm:grid-cols-2 md:grid-cols-3 lg:grid-cols-4 gap-4 md:gap-6">
            {slots
              .slice(0, VISIBLE_COUNT)
              .map((product, index) => (
                <AnimatedCard
                  key={`popular-card-${index}`}
                  product={product}
                  index={index}
                />
              ))}
          </div>
        )}
      </div>
    </section>
  );
};

export default PopularProducts;